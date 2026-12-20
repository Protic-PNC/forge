#!/usr/bin/env python3
"""
academic_complexity_guard.py
Deterministic ZPD & Anti-Over-Engineering Code Guard untuk FORGE Profil `academic` (Pure Stdlib, 0 pip install).

Kegunaan:
Memindai berkas kode aplikasi yang berubah (atau seluruh repo dengan `--all`) pada saat `/review` di proyek
`rigor_tier: "academic"` untuk menegakkan batas praktis ramah mahasiswa secara objektif:
1. BLOCK (Exit Code 1) — Konstruk Produksi Terlarang:
   - `row_locking`         : `FOR UPDATE`, `lockForUpdate()`, `sharedLock()`
   - `file_or_cache_lock`  : OS `flock()`, `Cache::lock()`
   - `rate_limiter_infra`  : Filter/Middleware RateLimiter (`RateLimitFilter`, `ratelimit:`, `throttle:`)
   - `idempotency_infra`   : `IdempotencyKey`, `idempotency_key`, `X-Idempotency-Key`
   - `over_abstraction`    : Folder/kelas Clean Architecture berlapis (`DTO`, `usecases/`, `datasources/`,
                             `repositories/`, `*_repository_impl.*`, `*_remote_datasource.*`, atau `interface` fitur)
2. WARN (Exit Code 0) — Keterbacaan & Bloat (terkalibrasi untuk proyek mahasiswa):
   - `file_too_long`       : Berkas kode aplikasi > 350 baris (default, dapat diatur `--max-lines`)
   - `deep_nesting`        : Nesting logika non-UI > 5 lapis indentasi (mengabaikan widget tree `.dart`/`.tsx`/`.jsx`)

Escape Hatch (bila dosen memang menugaskan materi tersebut):
Tambahkan komentar `forge-academic-allow: <rule_id>` (atau `forge-academic-allow: all`) di dalam berkas terkait.
"""

import argparse
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

SOURCE_EXTS = (".php", ".dart", ".ts", ".tsx", ".js", ".jsx", ".py", ".go", ".kt", ".swift", ".java")
UI_TREE_EXTS = (".dart", ".tsx", ".jsx")

IGNORED_DIRS = {
    "vendor", "node_modules", "build", ".git", ".dart_tool", "writable", "storage",
    "public", "dist", ".next", ".astro", "tests", "test", "_support", "config",
    "android", "ios", "web", "linux", "macos", "windows", ".agents", "docs",
    "bootstrap", ".idea", ".vscode", "migrations", "seeds", "seeders", "factories",
}
IGNORED_PATH_PARTS = (
    "/views/errors/",
    "/app/config/",
    "/app/views/welcome_message.php",
    "/app/database/seeds/",
    "/app/database/migrations/",
)
IGNORED_FILENAMES = {
    "basecontroller.php",
    "baseapicontroller.php",
    "controller.php",
    "welcome_message.php",
}

FORBIDDEN_CONTENT_RULES = [
    (
        "row_locking",
        re.compile(r"\bFOR\s+UPDATE\b|\blockForUpdate\s*\(|\bsharedLock\s*\(", re.IGNORECASE),
        "Row-level locking (`FOR UPDATE` / `lockForUpdate`) melampaui batas profil `academic`. Gunakan query UPDATE/validasi linear sederhana.",
    ),
    (
        "file_or_cache_lock",
        re.compile(r"\bflock\s*\(|Cache::lock\s*\(", re.IGNORECASE),
        "Lock sistem berkas/cache (`flock()` / `Cache::lock()`) melampaui batas profil `academic`.",
    ),
    (
        "rate_limiter_infra",
        re.compile(r"\bRateLimitFilter\b|['\"]ratelimit:|throttle:\d+|class\s+\w*RateLimit\w*", re.IGNORECASE),
        "Infrastruktur Rate Limiter filter/middleware melampaui batas profil `academic` (cooldown ringan per aksi di controller tetap diperbolehkan).",
    ),
    (
        "idempotency_infra",
        re.compile(r"\bIdempotencyKey\b|\bidempotency_key\b|X-Idempotency-Key", re.IGNORECASE),
        "Pola Idempotency Key infrastruktur melampaui batas profil `academic`.",
    ),
    (
        "over_abstraction_interface",
        re.compile(r"^\s*(?:interface\s+[A-Z]\w+|abstract\s+class\s+\w*(?:Repository|DataSource|UseCase|Gateway)\w*)", re.MULTILINE),
        "Deklarasi Interface/Abstract berlapis pada kode fitur melampaui batas ZPD `academic` (tulis langsung `Controller → Model` atau `Provider → ApiService`).",
    ),
]

OVER_ABSTRACTION_PATH_RE = re.compile(
    r"(?:^|/)(?:usecases?|datasources?|repositories|dto)(?:/|$)|(?:dto|repositoryinterface|gatewayinterface)\.php$|(?:_repository_impl|_remote_datasource)\.dart$",
    re.IGNORECASE,
)

ALLOW_DIRECTIVE_RE = re.compile(r"forge-academic-allow\s*:\s*([a-z0-9_,\s-]+)", re.IGNORECASE)


def should_ignore_path(rel_path):
    norm = rel_path.replace("\\", "/")
    low = norm.lower()
    parts = [p for p in low.split("/") if p]
    if any(p in IGNORED_DIRS or p.startswith(".") for p in parts[:-1]):
        return True
    if parts and parts[-1] in IGNORED_FILENAMES:
        return True
    wrapped = f"/{low}"
    if any(seg in wrapped for seg in IGNORED_PATH_PARTS):
        return True
    return not low.endswith(SOURCE_EXTS)


def extract_allowed_rules(text):
    allowed = set()
    for m in ALLOW_DIRECTIVE_RE.finditer(text):
        for tok in re.split(r"[\s,]+", m.group(1).strip().lower()):
            if tok:
                allowed.add(tok)
    return allowed


def collect_changed_files(target_root):
    files = set()
    try:
        st = subprocess.run(
            ["git", "-C", target_root, "status", "--porcelain", "-uall"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=5,
        )
        if st.returncode == 0:
            for line in st.stdout.splitlines():
                if len(line) >= 4:
                    path = line[3:].strip()
                    if " -> " in path:
                        path = path.split(" -> ", 1)[1].strip()
                    path = path.strip('"')
                    if path:
                        files.add(path)
    except Exception:
        pass

    # Cek juga diff terhadap branch main bila sedang di feature branch
    try:
        br = subprocess.run(
            ["git", "-C", target_root, "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=3,
        )
        if br.returncode == 0 and br.stdout.strip() not in ("main", "master", "HEAD"):
            df = subprocess.run(
                ["git", "-C", target_root, "diff", "--name-only", "main...HEAD"],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=5,
            )
            if df.returncode == 0:
                for line in df.stdout.splitlines():
                    if line.strip():
                        files.add(line.strip())
    except Exception:
        pass

    return sorted(files)


def collect_all_files(target_root):
    found = []
    for dp, dns, fns in os.walk(target_root):
        dns[:] = [d for d in dns if d.lower() not in IGNORED_DIRS and not d.startswith(".")]
        for fn in sorted(fns):
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, target_root)
            if not should_ignore_path(rel):
                found.append(rel)
    return found


def strip_comments_for_scan(line, ext):
    stripped = line.strip()
    if stripped.startswith(("//", "#", "*", "/*")):
        return ""
    return line


def analyze_file(target_root, rel_path, max_lines=350):
    abs_path = os.path.join(target_root, rel_path)
    if not os.path.isfile(abs_path) or should_ignore_path(rel_path):
        return [], []

    try:
        text = open(abs_path, "r", encoding="utf-8", errors="replace").read()
    except Exception:
        return [], []

    allowed = extract_allowed_rules(text)
    if "all" in allowed:
        return [], []

    blocks = []
    warnings = []
    norm_rel = rel_path.replace("\\", "/")
    ext = os.path.splitext(norm_rel)[1].lower()
    lines = text.splitlines()

    # 1. Cek pola path Over-Abstraction (Clean Architecture / DTO)
    if "over_abstraction_path" not in allowed and OVER_ABSTRACTION_PATH_RE.search(norm_rel):
        blocks.append({
            "file": norm_rel,
            "line": 1,
            "rule": "over_abstraction_path",
            "severity": "BLOCK",
            "message": "Struktur folder/file berlapis (`DTO`/`repositories`/`datasources`/`usecases`) melampaui batas kesederhanaan `academic`.",
        })

    # 2. Cek konstruk produksi terlarang baris demi baris (abaikan baris komentar murni)
    for idx, raw_line in enumerate(lines, 1):
        code_line = strip_comments_for_scan(raw_line, ext)
        if not code_line:
            continue
        for rule_id, pat, msg in FORBIDDEN_CONTENT_RULES:
            if rule_id in allowed:
                continue
            if pat.search(code_line):
                blocks.append({
                    "file": norm_rel,
                    "line": idx,
                    "rule": rule_id,
                    "severity": "BLOCK",
                    "message": msg,
                    "snippet": raw_line.strip()[:100],
                })

    # 3. Cek panjang file (kalibrasi > 350 baris)
    if "file_too_long" not in allowed and len(lines) > max_lines:
        warnings.append({
            "file": norm_rel,
            "line": len(lines),
            "rule": "file_too_long",
            "severity": "WARN",
            "message": f"Ukuran file {len(lines)} baris (> {max_lines}); pertimbangkan memecah fungsi/bagian agar tetap mudah dijelaskan mahasiswa dalam <= 2 menit.",
        })

    # 4. Cek nesting logika berlebih pada berkas non-UI (> 5 level indentasi)
    if "deep_nesting" not in allowed and ext not in UI_TREE_EXTS:
        max_indent = 0
        deepest_line = 0
        for idx, raw_line in enumerate(lines, 1):
            code_line = strip_comments_for_scan(raw_line, ext)
            if not code_line.strip():
                continue
            expanded = raw_line.expandtabs(4)
            lead = len(expanded) - len(expanded.lstrip(" "))
            if lead > max_indent and re.match(r"^\s*(?:if|else|elseif|for|foreach|while|switch|try|catch)\b", raw_line):
                max_indent = lead
                deepest_line = idx
        if max_indent >= 24:  # >= 6 level x 4 spasi
            warnings.append({
                "file": norm_rel,
                "line": deepest_line,
                "rule": "deep_nesting",
                "severity": "WARN",
                "message": f"Alur kontrol bersarang terlalu dalam (~{max_indent // 4} level di baris {deepest_line}); gunakan early return agar mudah dibaca.",
            })

    return blocks, warnings


def main():
    parser = argparse.ArgumentParser(description="FORGE Academic ZPD & Anti-Over-Engineering Code Guard (Pure Stdlib).")
    parser.add_argument("--target-root", default=".", help="Path root repositori proyek target")
    parser.add_argument("--all", action="store_true", help="Pindai seluruh berkas sumber aplikasi (bukan hanya git diff)")
    parser.add_argument("--files", nargs="+", help="Daftar path file relatif spesifik untuk dipindai")
    parser.add_argument("--max-lines", type=int, default=350, help="Ambang peringatan panjang file (default: 350)")
    parser.add_argument("--json", action="store_true", help="Output JSON terstruktur")
    args = parser.parse_args()

    target_root = os.path.abspath(args.target_root)
    if args.files:
        candidates = [f for f in args.files if not should_ignore_path(f)]
        scope = "explicit-files"
    elif args.all:
        candidates = collect_all_files(target_root)
        scope = "full-repo"
    else:
        candidates = [f for f in collect_changed_files(target_root) if not should_ignore_path(f)]
        scope = "git-changed"

    all_blocks = []
    all_warnings = []
    for rel in candidates:
        b, w = analyze_file(target_root, rel, max_lines=args.max_lines)
        all_blocks.extend(b)
        all_warnings.extend(w)

    verdict = "BLOCK" if all_blocks else ("WARN" if all_warnings else "PASS")
    report = {
        "ok": len(all_blocks) == 0,
        "verdict": verdict,
        "scope": scope,
        "scanned_files": len(candidates),
        "block_count": len(all_blocks),
        "warn_count": len(all_warnings),
        "blocks": all_blocks,
        "warnings": all_warnings,
    }

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        sys.exit(0 if report["ok"] else 1)

    badge = {"PASS": "✅ PASS — BERSIH & SESUAI ZPD ACADEMIC", "WARN": "⚠️ WARN — LOLOS DENGAN CATATAN KETERBACAAN", "BLOCK": "🔴 BLOCK — TERDETEKSI OVER-ENGINEERING / KONSTRUK PRODUCTION"}[verdict]
    print(f"**Vonis Academic Complexity Guard ({scope}): {badge}**")
    print(f"- Berkas Dipindai: {len(candidates)} | Block: {len(all_blocks)} | Warn: {len(all_warnings)}\n")

    if all_blocks:
        print("🚨 **Pelanggaran Batas Praktis `academic` (Wajib Disederhanakan / Escape Hatch):**")
        for it in all_blocks[:25]:
            print(f"  - [{it['rule']}] `{it['file']}:{it['line']}` — {it['message']}")
        if len(all_blocks) > 25:
            print(f"  ... dan {len(all_blocks) - 25} temuan BLOCK lainnya.")
        print("\n💡 *Jika dosen memang menugaskan teknik tersebut, tambahkan komentar `forge-academic-allow: <rule_id>` di file terkait.*\n")

    if all_warnings:
        print("⚠️ **Catatan Keterbacaan (`[simplicity]` / `[readability]`):**")
        for it in all_warnings[:15]:
            print(f"  - [{it['rule']}] `{it['file']}:{it['line']}` — {it['message']}")
        if len(all_warnings) > 15:
            print(f"  ... dan {len(all_warnings) - 15} peringatan lainnya.")

    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
