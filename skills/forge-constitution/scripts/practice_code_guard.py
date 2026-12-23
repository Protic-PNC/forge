#!/usr/bin/env python3
"""
practice_code_guard.py
Pengaman Ringan Read-Only & Pemindai Pola Sintaks untuk FORGE Profil `practice` (Pure Stdlib, 0 pip install).

Dua mode kegunaan:
1. Mode Audit Ketikan Manual (default — dipakai di `/cek` & `/debug`):
   - Menjalankan syntax checker lokal bila tersedia di PATH (`php -l`, `node --check`, `compile()` Python).
   - Memeriksa keamanan dasar level pemula (SQLi langsung dari `$_POST`/`$_GET` ke `mysqli_query`,
     kebocoran secret key nyata di luar `.example.*`, perbandingan password polos, `echo $_GET/$_POST` mentah).
   - 100% READ-ONLY: tidak pernah memodifikasi kode mahasiswa.

2. Mode Memori Faktual (`--scan-patterns` — dipakai di `/step` & `/simulasi`):
   - Memindai seluruh file kode sumber proyek di disk (`< 50 ms`) untuk mendata pola sintaks apa saja
     yang benar-benar sudah pernah diketik mahasiswa beserta file & nomor barisnya.
   - Menjadi dasar Adaptive Fading (`[BARU]` -> `L1+` vs `[ULANG]` -> `L1` menunjuk file milik mahasiswa sendiri).

Contoh Pemakaian:
  python practice_code_guard.py --target-root "."
  python practice_code_guard.py --target-root "." --all
  python practice_code_guard.py --target-root "." --files admin/login.php
  python practice_code_guard.py --target-root "." --scan-patterns
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

CODE_EXTENSIONS = {".php", ".html", ".htm", ".css", ".js", ".mjs", ".sql", ".py"}
SKIP_DIRS = {
    ".git", ".agents", "node_modules", "vendor", "dist", "build", "__pycache__",
    ".venv", "venv", "panduan", "docs", "images", "img", "fonts",
}

ALLOW_RE = re.compile(r"forge-(?:practice|entry)-allow\s*:\s*([a-z0-9_,\s-]+)", re.IGNORECASE)
PLACEHOLDER_HINTS = ("your_", "your-", "isi_", "placeholder", "example", "ganti_", "xxx", "changeme", "<")

SECRET_PATTERNS = [
    ("Midtrans Server Key", re.compile(r"\b(?:SB-)?Mid-server-[A-Za-z0-9_-]{10,}\b")),
    ("GitHub PAT", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("OpenAI/Anthropic Key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b")),
]

RAW_SQLI_RE = re.compile(
    r"(?:mysqli_query|->query)\s*\([^;\n]*\$_(?:POST|GET|REQUEST)\b",
    re.IGNORECASE,
)
PLAINTEXT_PWD_RE = re.compile(
    r"(?:\$password|\$_POST\s*\[\s*['\"]password['\"]\s*\])\s*===?\s*\$\w+\s*\[\s*['\"]password['\"]\s*\]"
    r"|\$\w+\s*\[\s*['\"]password['\"]\s*\]\s*===?\s*(?:\$password|\$_POST\s*\[\s*['\"]password['\"]\s*\])",
    re.IGNORECASE,
)
RAW_ECHO_SUPERGLOBAL_RE = re.compile(
    r"\b(?:echo|print)\s+[^;\n]*\$_(?:GET|POST|REQUEST)\s*\[",
    re.IGNORECASE,
)

# Pola sintaks fundamental yang dipindai pada --scan-patterns
PATTERN_CATALOG = [
    ("PHP: session_start()", {".php"}, re.compile(r"\bsession_start\s*\(")),
    ("PHP: require_once / include_once", {".php"}, re.compile(r"\b(?:require|include)(?:_once)?\b")),
    ("PHP: $_POST / $_GET", {".php"}, re.compile(r"\$_(?:POST|GET)\s*\[")),
    ("PHP: mysqli_connect", {".php"}, re.compile(r"\bmysqli_connect\s*\(")),
    ("PHP: mysqli_prepare", {".php"}, re.compile(r"\bmysqli_prepare\s*\(")),
    ("PHP: mysqli_stmt_bind_param", {".php"}, re.compile(r"\bmysqli_stmt_bind_param\s*\(")),
    ("PHP: mysqli_insert_id", {".php"}, re.compile(r"\bmysqli_insert_id\s*\(")),
    ("PHP: password_hash / password_verify", {".php"}, re.compile(r"\bpassword_(?:hash|verify)\s*\(")),
    ("PHP: htmlspecialchars", {".php"}, re.compile(r"\bhtmlspecialchars\s*\(")),
    ("PHP: header('Location: ...')", {".php"}, re.compile(r"\bheader\s*\(\s*['\"]Location:", re.IGNORECASE)),
    ("PHP: cURL (curl_init)", {".php"}, re.compile(r"\bcurl_init\s*\(")),
    ("JS: addEventListener", {".js", ".mjs", ".php", ".html", ".htm"}, re.compile(r"\.addEventListener\s*\(")),
    ("JS: DOM Selector (getElementById/querySelector)", {".js", ".mjs", ".php", ".html", ".htm"}, re.compile(r"\bdocument\.(?:getElementById|querySelector(?:All)?)\s*\(")),
    ("JS: fetch()", {".js", ".mjs", ".php", ".html", ".htm"}, re.compile(r"\bfetch\s*\(")),
    ("HTML: <form>", {".php", ".html", ".htm"}, re.compile(r"<form\b", re.IGNORECASE)),
    ("CSS: Flexbox / Grid", {".css"}, re.compile(r"display\s*:\s*(?:flex|grid)\b", re.IGNORECASE)),
    ("CSS: @media Responsive", {".css"}, re.compile(r"@media\b", re.IGNORECASE)),
    ("SQL: CREATE TABLE", {".sql"}, re.compile(r"\bCREATE\s+TABLE\b", re.IGNORECASE)),
    ("SQL: FOREIGN KEY", {".sql"}, re.compile(r"\bFOREIGN\s+KEY\b", re.IGNORECASE)),
    ("Python: def function", {".py"}, re.compile(r"^\s*def\s+\w+\s*\(")),
    ("Python: try/except", {".py"}, re.compile(r"^\s*except\b")),
]


def is_allowed(text, rule_id):
    for m in ALLOW_RE.finditer(text):
        tokens = [t.strip().lower() for t in re.split(r"[,\s]+", m.group(1)) if t.strip()]
        if "all" in tokens or rule_id.lower() in tokens:
            return True
    return False


def collect_all_files(target_root):
    collected = []
    for dp, dns, fns in os.walk(target_root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in sorted(fns):
            ext = os.path.splitext(fn)[1].lower()
            if ext in CODE_EXTENSIONS:
                collected.append(os.path.join(dp, fn))
    return collected


def collect_changed_files(target_root):
    if not os.path.isdir(os.path.join(target_root, ".git")):
        return None
    try:
        p = subprocess.run(
            ["git", "-C", target_root, "status", "--porcelain"],
            capture_output=True, text=True, timeout=3, encoding="utf-8", errors="replace",
        )
        if p.returncode != 0:
            return None
        files = []
        for raw_line in p.stdout.splitlines():
            if len(raw_line) < 4:
                continue
            rel = raw_line[3:].strip()
            if " -> " in rel:
                rel = rel.split(" -> ", 1)[1].strip()
            rel = rel.strip('"')
            parts = rel.replace("\\", "/").split("/")
            if any(pt in SKIP_DIRS or pt.startswith(".") for pt in parts[:-1]):
                continue
            full = os.path.join(target_root, rel)
            if os.path.isfile(full) and os.path.splitext(full)[1].lower() in CODE_EXTENSIONS:
                files.append(full)
        return files
    except Exception:
        return None


def check_syntax_file(full_path, rel_path, text, php_bin, node_bin):
    ext = os.path.splitext(full_path)[1].lower()
    if ext == ".php" and php_bin:
        try:
            p = subprocess.run(
                [php_bin, "-l", full_path],
                capture_output=True, text=True, timeout=4, encoding="utf-8", errors="replace",
            )
            if p.returncode != 0:
                err_msg = (p.stderr or p.stdout or "PHP syntax error").strip().splitlines()[0]
                m_line = re.search(r"on line\s+(\d+)", err_msg, re.IGNORECASE)
                ln = int(m_line.group(1)) if m_line else 1
                return [{
                    "severity": "BLOCK",
                    "rule": "syntax_error",
                    "file": rel_path,
                    "line": ln,
                    "message": f"Syntax error PHP: {err_msg}",
                }]
        except Exception:
            pass
    elif ext in (".js", ".mjs") and node_bin:
        try:
            p = subprocess.run(
                [node_bin, "--check", full_path],
                capture_output=True, text=True, timeout=4, encoding="utf-8", errors="replace",
            )
            if p.returncode != 0:
                lines = [ln.strip() for ln in (p.stderr or p.stdout or "").splitlines() if ln.strip()]
                err_msg = lines[-1] if lines else "JavaScript syntax error"
                m_line = re.search(r":(\d+)\b", lines[0] if lines else "")
                ln = int(m_line.group(1)) if m_line else 1
                return [{
                    "severity": "BLOCK",
                    "rule": "syntax_error",
                    "file": rel_path,
                    "line": ln,
                    "message": f"Syntax error JS: {err_msg}",
                }]
        except Exception:
            pass
    elif ext == ".py":
        try:
            compile(text, rel_path, "exec")
        except SyntaxError as e:
            return [{
                "severity": "BLOCK",
                "rule": "syntax_error",
                "file": rel_path,
                "line": e.lineno or 1,
                "message": f"Syntax error Python: {e.msg}",
            }]
    return []


def inspect_file(target_root, full_path, php_bin, node_bin):
    rel_path = os.path.relpath(full_path, target_root).replace("\\", "/")
    ext = os.path.splitext(full_path)[1].lower()
    is_example = ".example." in os.path.basename(full_path).lower()
    try:
        text = open(full_path, "r", encoding="utf-8", errors="replace").read()
    except Exception:
        return []

    findings = []
    findings.extend(check_syntax_file(full_path, rel_path, text, php_bin, node_bin))

    lines = text.splitlines()

    # 1. Secret key leak check (abaikan file .example.*)
    if not is_example and not is_allowed(text, "hardcoded_secret_key"):
        for idx, line in enumerate(lines, start=1):
            low = line.lower()
            if any(h in low for h in PLACEHOLDER_HINTS):
                continue
            for label, pat in SECRET_PATTERNS:
                if pat.search(line):
                    findings.append({
                        "severity": "BLOCK",
                        "rule": "hardcoded_secret_key",
                        "file": rel_path,
                        "line": idx,
                        "message": f"Terdeteksi pola rahasia nyata ({label}) — pindahkan ke file config yang masuk .gitignore.",
                    })
                    break

    if ext == ".php":
        # 2. Raw SQL Injection via $_POST/$_GET/$_REQUEST di mysqli_query/query
        if not is_allowed(text, "sql_injection_raw"):
            for idx, line in enumerate(lines, start=1):
                if RAW_SQLI_RE.search(line):
                    findings.append({
                        "severity": "BLOCK",
                        "rule": "sql_injection_raw",
                        "file": rel_path,
                        "line": idx,
                        "message": "Input $_POST/$_GET/$_REQUEST disisipkan langsung ke query SQL — gunakan mysqli_prepare() + bind_param().",
                    })

        # 3. Plaintext password comparison (WARN edukatif)
        if not is_allowed(text, "plaintext_password_hint"):
            for idx, line in enumerate(lines, start=1):
                if PLAINTEXT_PWD_RE.search(line):
                    findings.append({
                        "severity": "WARN",
                        "rule": "plaintext_password_hint",
                        "file": rel_path,
                        "line": idx,
                        "message": "Password dibandingkan langsung sebagai teks — gunakan password_verify($password, $user['password']).",
                    })

        # 4. Raw echo $_GET/$_POST tanpa htmlspecialchars (WARN edukatif)
        if not is_allowed(text, "unescaped_superglobal_echo"):
            for idx, line in enumerate(lines, start=1):
                if RAW_ECHO_SUPERGLOBAL_RE.search(line) and "htmlspecialchars" not in line.lower():
                    findings.append({
                        "severity": "WARN",
                        "rule": "unescaped_superglobal_echo",
                        "file": rel_path,
                        "line": idx,
                        "message": "Mencetak $_GET/$_POST langsung ke HTML berisiko XSS — bungkus dengan htmlspecialchars(..., ENT_QUOTES, 'UTF-8').",
                    })

    return findings


def scan_patterns(target_root):
    files = collect_all_files(target_root)
    summary = {}
    for label, _, _ in PATTERN_CATALOG:
        summary[label] = {"count": 0, "examples": []}

    for fp in files:
        ext = os.path.splitext(fp)[1].lower()
        rel = os.path.relpath(fp, target_root).replace("\\", "/")
        try:
            lines = open(fp, "r", encoding="utf-8", errors="replace").read().splitlines()
        except Exception:
            continue
        for label, exts, pat in PATTERN_CATALOG:
            if ext not in exts:
                continue
            for idx, line in enumerate(lines, start=1):
                if pat.search(line):
                    summary[label]["count"] += 1
                    if len(summary[label]["examples"]) < 3:
                        loc = f"{rel}:{idx}"
                        if loc not in summary[label]["examples"]:
                            summary[label]["examples"].append(loc)

    active = {k: v for k, v in summary.items() if v["count"] > 0}
    return {
        "mode": "scan-patterns",
        "files_scanned": len(files),
        "patterns_found": active,
    }


def main():
    parser = argparse.ArgumentParser(description="FORGE Practice Code Guard & Pattern Scanner (Read-Only, Pure Stdlib).")
    parser.add_argument("--target-root", default=".", help="Path root proyek mahasiswa")
    parser.add_argument("--all", action="store_true", help="Pindai seluruh file kode sumber proyek")
    parser.add_argument("--files", nargs="+", help="Pindai hanya daftar file tertentu (relatif terhadap target-root)")
    parser.add_argument("--scan-patterns", action="store_true", help="Pindai pola sintaks yang sudah diketik di disk untuk Adaptive Fading")
    parser.add_argument("--json", action="store_true", help="Output format JSON")
    args = parser.parse_args()

    target_root = os.path.abspath(args.target_root)

    if args.scan_patterns:
        report = scan_patterns(target_root)
        if args.json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            sys.exit(0)
        print(f"**Memori Pola Sintaks di Disk (`--scan-patterns` — {report['files_scanned']} berkas):**")
        if not report["patterns_found"]:
            print("- Belum ada pola sintaks utama terdeteksi (seluruh pola berstatus `[BARU]` → gunakan `L1+`).")
        else:
            for label, info in report["patterns_found"].items():
                ex = ", ".join(f"`{e}`" for e in info["examples"])
                print(f"  - **{label}** ({info['count']}x — contoh: {ex})")
        sys.exit(0)

    if args.files:
        scope = "explicit-files"
        files = []
        for f in args.files:
            fp = f if os.path.isabs(f) else os.path.join(target_root, f)
            if os.path.isfile(fp):
                files.append(fp)
    elif args.all:
        scope = "full-repo"
        files = collect_all_files(target_root)
    else:
        changed = collect_changed_files(target_root)
        if changed:
            scope = "git-changed"
            files = changed
        else:
            scope = "full-repo"
            files = collect_all_files(target_root)

    php_bin = shutil.which("php")
    node_bin = shutil.which("node")

    all_findings = []
    for fp in files:
        all_findings.extend(inspect_file(target_root, fp, php_bin, node_bin))

    blocks = [f for f in all_findings if f["severity"] == "BLOCK"]
    warns = [f for f in all_findings if f["severity"] == "WARN"]

    report = {
        "ok": len(blocks) == 0,
        "scope": scope,
        "files_scanned": len(files),
        "tools_detected": {"php": bool(php_bin), "node": bool(node_bin), "python": True},
        "block_count": len(blocks),
        "warn_count": len(warns),
        "blocks": blocks,
        "warns": warns,
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        sys.exit(0 if report["ok"] else 1)

    tools_str = ", ".join(k for k, v in report["tools_detected"].items() if v)
    verdict = "✅ PASS — SINTAKS & KEAMANAN DASAR AMAN" if report["ok"] else "🔴 PERLU PERBAIKAN — ADA ERROR SINTAKS / KEAMANAN DASAR"
    print(f"**Vonis Practice Code Guard ({scope}): {verdict}**")
    print(f"- Berkas Dipindai: {report['files_scanned']} | Block: {len(blocks)} | Warn: {len(warns)} | Checker aktif: {tools_str}\n")

    if blocks:
        print("🚨 **Wajib Diperbaiki Sendiri di VS Code:**")
        for b in blocks[:20]:
            print(f"  - [{b['rule']}] `{b['file']}:{b['line']}` — {b['message']}")
        if len(blocks) > 20:
            print(f"  ... dan {len(blocks) - 20} temuan lainnya.")

    if warns:
        print("\n⚠️ **Catatan Edukatif Keamanan / Kerapian:**")
        for w in warns[:15]:
            print(f"  - [{w['rule']}] `{w['file']}:{w['line']}` — {w['message']}")
        if len(warns) > 15:
            print(f"  ... dan {len(warns) - 15} catatan lainnya.")

    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
