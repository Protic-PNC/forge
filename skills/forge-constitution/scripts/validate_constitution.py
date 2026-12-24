#!/usr/bin/env python3
"""
validate_constitution.py
Validator Deterministik 8-Invariant Kepatuhan Google Antigravity Rules & Skills (Pure Stdlib, 0 pip install).
Bagian dari FORGE Constitution Engine.

Kegunaan:
1. Mode Proyek Mahasiswa (--target-root "."):
   Memastikan 100% berkas `.agents/rules/*.md` dan `.agents/skills/*/SKILL.md` hasil
   `/forge-constitution` atau `/forge-update` akan TERBACA RESMI oleh Google Antigravity
   (0% risiko silent discard, 0% UTF-8 BOM, 0% unknown YAML keys pada rules, 0% placeholder bocor,
   < 24 KB/file, < 20.000 token agregat always_on, dan 0 subdirektori bersarang di rules/).
2. Mode Blueprint FORGE (--blueprint-mode):
   Memvalidasi seluruh 7 rule template dan seluruh skill template di direktori `blueprints/`.

Contoh Pemakaian:
  python validate_constitution.py --target-root "."
  python validate_constitution.py --blueprint-mode --forge-root "."
  python validate_constitution.py --target-root "." --json
"""

import argparse
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

OFFICIAL_RULE_KEYS = {"trigger", "description", "globs", "glob"}
VALID_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}
MAX_RULE_BYTES = 24000
WARN_RULE_BYTES = 20000
MAX_ALWAYS_ON_TOKENS = 20000
WARN_ALWAYS_ON_TOKENS = 16000

RULE_BLUEPRINT_NAMES = {
    "00-router.template.md",
    "master_rules.template.md",
    "persona_mentor.template.md",
    "meta_rules.template.md",
    "architecture.template.md",
    "git_workflow.template.md",
    "design.template.md",
}

PRACTICE_RULE_BLUEPRINT_NAMES = {
    "00-router.template.md",
    "mentor_practice.template.md",
    "project_contract.template.md",
}
PRACTICE_NON_AGENT_TEMPLATES = {
    "prompt_tutor_web.template.md",
    "blueprint_bersama.template.md",
    "panduan_mandiri.template.md",
}


def parse_frontmatter(raw_bytes):
    """Parse YAML frontmatter secara deterministik tanpa dependensi eksternal."""
    errors = []
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        errors.append("UTF8_BOM_DETECTED: Byte pertama mengandung BOM (\\xef\\xbb\\xbf) yang merusak parser frontmatter.")

    text = raw_bytes.lstrip(b"\xef\xbb\xbf").decode("utf-8", errors="replace")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append("MISSING_FRONTMATTER: Baris 1 wajib tepat '---'.")
        return None, "", errors

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break

    if end_idx is None:
        errors.append("UNCLOSED_FRONTMATTER: Tidak ditemukan penutup '---'.")
        return None, "", errors

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    data = {}
    i = 0
    while i < len(fm_lines):
        ln = fm_lines[i]
        stripped = ln.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", ln)
        if not m:
            errors.append(f"INVALID_YAML_LINE (L{i+2}): '{ln}'")
            i += 1
            continue
        key, val = m.group(1), m.group(2).strip()
        if val in (">-", ">", "|", "|-"):
            block = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith("  ") or fm_lines[i].strip() == ""):
                block.append(fm_lines[i].strip())
                i += 1
            data[key] = " ".join(x for x in block if x).strip()
            continue
        # Cek nilai unquoted mengandung ': ' yang berbahaya di YAML
        if val and not ((val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'"))):
            if ": " in val:
                errors.append(f"UNQUOTED_COLON_IN_YAML ({key}): Nilai mengandung ': ' tanpa tanda kutip.")
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        data[key] = val
        i += 1

    return data, body, errors


LEGACY_V2_TERM_RE = re.compile(
    r"(?:DEVELOPMENT_ROADMAP\.md|(?<![A-Za-z0-9_/-])/(?:edeate|grill-me|audit)(?![A-Za-z0-9_-]))"
)
UNRENDERED_TIER_RE = re.compile(r"<!--\s*TIER:(?:ACADEMIC|PRODUCTION)_(?:START|END)\s*-->")
TIER_PROD_BLOCK_RE = re.compile(r"<!--\s*TIER:PRODUCTION_START\s*-->.*?<!--\s*TIER:PRODUCTION_END\s*-->", re.DOTALL)
TIER_ACAD_TAG_RE = re.compile(r"<!--\s*TIER:ACADEMIC_(?:START|END)\s*-->")
ACADEMIC_BLUEPRINT_FORBIDDEN_PATTERNS = [
    ("Enterprise Code Standards", re.compile(r"Enterprise\s+Code\s+Standards", re.IGNORECASE)),
    ("5 Enterprise Matrix", re.compile(r"5\s+Enterprise\s+Matrix", re.IGNORECASE)),
    ("Policy Matrix & Service Pattern", re.compile(r"Policy\s+Matrix\s*&\s*Service\s+Pattern", re.IGNORECASE)),
    ("predikat Enterprise", re.compile(r"predikat\s+Enterprise", re.IGNORECASE)),
    ("docs/api/openapi.json", re.compile(r"docs/api/openapi\.json", re.IGNORECASE)),
    ("concurrency lock", re.compile(r"concurrency\s+lock", re.IGNORECASE)),
    ("references/ticket_variants.md", re.compile(r"references/ticket_variants\.md", re.IGNORECASE)),
]
FENCED_CODE_RE = re.compile(r"(?ms)^[ \t]*(`{3,4}|~{3,4}).*?^[ \t]*\1[ \t]*$")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
INLINE_LATEX_RE = re.compile(
    r"\$(?:\\(?:rightarrow|leftarrow|leftrightarrow|implies|iff|ge|geq|le|leq|approx|times|neq|cdot|pm|to|Rightarrow|Leftarrow)\b[^$\n]*|[<>]=?\s*\d+[^$\n]*)\$"
)
MCP_SECRET_PATTERNS = [
    ("GitHub Classic PAT", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("GitHub Fine-Grained PAT", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("GitHub OAuth/App Token", re.compile(r"\bgh[ousr]_[A-Za-z0-9]{20,}\b")),
    ("OpenAI/Anthropic Secret Key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
]


PENPOT_USER_TOKEN_RE = re.compile(r"userToken=([^&\s\"'<>]+)", re.IGNORECASE)
PLACEHOLDER_HINTS = ("your_", "your-", "placeholder", "replace", "example", "token_here", "key_here", "changeme", "xxx")


def find_secret_leaks(text):
    """Deteksi pola token/kredensial nyata yang tidak boleh masuk ke berkas template .example.json."""
    hits = []
    for label, pattern in MCP_SECRET_PATTERNS:
        if pattern.search(text):
            hits.append(label)
    for m in PENPOT_USER_TOKEN_RE.finditer(text):
        val = m.group(1).strip()
        low = val.lower()
        if len(val) >= 8 and not any(ch in val for ch in "[]{}<>") and not any(h in low for h in PLACEHOLDER_HINTS):
            hits.append("Penpot MCP userToken")
            break
    return hits


def find_legacy_v2_terms(text):
    """Deteksi sisa istilah legacy v2.x (umumnya berasal dari directives.* manifest lama)."""
    return sorted(set(LEGACY_V2_TERM_RE.findall(text)))


def find_inline_latex(text):
    """Deteksi inline LaTeX ($...$) di luar code block / inline code agar tidak tampil mentah di klien non-KaTeX."""
    cleaned = FENCED_CODE_RE.sub("", text)
    cleaned = INLINE_CODE_RE.sub("", cleaned)
    return sorted(set(INLINE_LATEX_RE.findall(cleaned)))


def check_rule_file(path, check_placeholders=True):
    raw = open(path, "rb").read()
    size_bytes = len(raw)
    fm, body, errors = parse_frontmatter(raw)
    warnings = []
    trigger = None

    if fm is not None:
        unknown = sorted(set(fm.keys()) - OFFICIAL_RULE_KEYS)
        if unknown:
            errors.append(
                f"UNKNOWN_RULE_YAML_KEYS: {unknown} (Gunakan hanya key resmi Antigravity: {sorted(OFFICIAL_RULE_KEYS)}; pindahkan metadata FORGE ke <!-- forge_meta: ... --> di bawah '---')."
            )
        trigger = fm.get("trigger")
        if not trigger:
            errors.append("MISSING_TRIGGER: Key 'trigger' wajib ada agar tidak di-silently discard oleh Antigravity.")
        elif trigger not in VALID_TRIGGERS:
            errors.append(f"INVALID_TRIGGER: '{trigger}' tidak valid (wajib snake_case: {sorted(VALID_TRIGGERS)}).")

        desc = (fm.get("description") or "").strip()
        if not desc:
            errors.append("MISSING_DESCRIPTION: Key 'description' wajib diisi non-kosong (wajib untuk model_decision & fallback budget always_on).")

        if trigger == "glob" and not (fm.get("globs") or fm.get("glob")):
            errors.append("MISSING_GLOBS: Rule bertipe 'glob' wajib mendefinisikan key 'globs'.")

    if size_bytes > MAX_RULE_BYTES:
        errors.append(f"RULE_OVER_24KB: Ukuran {size_bytes} B melebihi batas keras Antigravity ({MAX_RULE_BYTES} B).")
    elif size_bytes > WARN_RULE_BYTES:
        warnings.append(f"RULE_NEAR_24KB: Ukuran {size_bytes} B mendekati batas 24 KB.")

    if check_placeholders:
        full_text = raw.decode("utf-8", errors="replace")
        if re.search(r"\{\{[A-Z0-9_]+\}\}", full_text):
            errors.append("UNRENDERED_PLACEHOLDER: Masih ditemukan placeholder '{{VAR}}' yang belum disubstitusi.")
        if "<!-- GENERATION_DIRECTIVE:" in full_text:
            errors.append("UNRENDERED_DIRECTIVE: Masih ditemukan blok '<!-- GENERATION_DIRECTIVE:' yang belum dirender.")
        if UNRENDERED_TIER_RE.search(full_text):
            errors.append("UNRENDERED_TIER_TAG: Masih ditemukan tag '<!-- TIER:... -->' yang belum dirender.")
        legacy_hits = find_legacy_v2_terms(full_text)
        if legacy_hits:
            warnings.append(
                f"LEGACY_V2_TERM_IN_RENDERED: Ditemukan istilah legacy v2.x {legacy_hits} "
                "(perbarui teks terkait di `.agents/forge_manifest.json` -> `directives.*` ke `ROADMAP.md` / `/feature-spec` / `/design-review` / `/review`)."
            )
        latex_hits = find_inline_latex(full_text)
        if latex_hits:
            warnings.append(
                f"INLINE_LATEX_IN_RENDERED: Ditemukan sintaks inline LaTeX {latex_hits} yang tampil mentah di klien non-KaTeX "
                "(ganti ke Unicode polos `→`, `⇒`, `≥`, `≤`, `>` di `.agents/forge_manifest.json` -> `directives.*`)."
            )

    return {
        "file": path,
        "kind": "rule",
        "trigger": trigger,
        "bytes": size_bytes,
        "est_tokens": max(1, size_bytes // 4),
        "errors": errors,
        "warnings": warnings,
    }


def check_skill_file(path, check_placeholders=True):
    raw = open(path, "rb").read()
    size_bytes = len(raw)
    fm, body, errors = parse_frontmatter(raw)
    warnings = []

    if fm is not None:
        if not (fm.get("name") or "").strip():
            errors.append("MISSING_SKILL_NAME: Key 'name' wajib ada di SKILL.md.")
        if not (fm.get("description") or "").strip():
            errors.append("MISSING_SKILL_DESCRIPTION: Key 'description' wajib ada di SKILL.md.")

    if check_placeholders:
        full_text = raw.decode("utf-8", errors="replace")
        if re.search(r"\{\{[A-Z0-9_]+\}\}", full_text):
            errors.append("UNRENDERED_PLACEHOLDER: Masih ditemukan placeholder '{{VAR}}' yang belum disubstitusi.")
        if "<!-- GENERATION_DIRECTIVE:" in full_text:
            errors.append("UNRENDERED_DIRECTIVE: Masih ditemukan blok '<!-- GENERATION_DIRECTIVE:' yang belum dirender.")
        if UNRENDERED_TIER_RE.search(full_text):
            errors.append("UNRENDERED_TIER_TAG: Masih ditemukan tag '<!-- TIER:... -->' yang belum dirender.")
        legacy_hits = find_legacy_v2_terms(full_text)
        if legacy_hits:
            warnings.append(
                f"LEGACY_V2_TERM_IN_RENDERED: Ditemukan istilah legacy v2.x {legacy_hits} "
                "(perbarui teks terkait di `.agents/forge_manifest.json` -> `directives.*` ke `ROADMAP.md` / `/feature-spec` / `/design-review` / `/review`)."
            )
        latex_hits = find_inline_latex(full_text)
        if latex_hits:
            warnings.append(
                f"INLINE_LATEX_IN_RENDERED: Ditemukan sintaks inline LaTeX {latex_hits} yang tampil mentah di klien non-KaTeX "
                "(ganti ke Unicode polos `→`, `⇒`, `≥`, `≤`, `>` di `.agents/forge_manifest.json` -> `directives.*`)."
            )

    return {
        "file": path,
        "kind": "skill",
        "trigger": "on_demand",
        "bytes": size_bytes,
        "est_tokens": max(1, size_bytes // 4),
        "errors": errors,
        "warnings": warnings,
    }


def validate_blueprints(forge_root):
    bp_dir = os.path.join(forge_root, "blueprints")
    results = []
    global_errors = []

    if not os.path.isdir(bp_dir):
        return {"ok": False, "mode": "blueprint", "results": [], "global_errors": [f"BLUEPRINTS_DIR_NOT_FOUND: {bp_dir}"]}

    for fn in sorted(os.listdir(bp_dir)):
        if not fn.endswith(".template.md"):
            continue
        fp = os.path.join(bp_dir, fn)
        if fn in RULE_BLUEPRINT_NAMES:
            results.append(check_rule_file(fp, check_placeholders=False))
        else:
            results.append(check_skill_file(fp, check_placeholders=False))

    always_on_tokens = sum(r["est_tokens"] for r in results if r["kind"] == "rule" and r["trigger"] == "always_on")
    if always_on_tokens > MAX_ALWAYS_ON_TOKENS:
        global_errors.append(f"ALWAYS_ON_BUDGET_EXCEEDED: Estimasi ~{always_on_tokens} token > batas {MAX_ALWAYS_ON_TOKENS}.")

    # Cek keseimbangan tag TIER & kebersihan CommonMark/Unicode di blueprints/*.template.md & references/*.md (non-upstream)
    for fn in sorted(os.listdir(bp_dir)):
        if not fn.endswith(".template.md"):
            continue
        txt = open(os.path.join(bp_dir, fn), "r", encoding="utf-8", errors="replace").read()
        for tname in ("ACADEMIC", "PRODUCTION"):
            starts = len(re.findall(rf"<!--\s*TIER:{tname}_START\s*-->", txt))
            ends = len(re.findall(rf"<!--\s*TIER:{tname}_END\s*-->", txt))
            if starts != ends:
                global_errors.append(f"UNBALANCED_TIER_TAG in '{fn}': TIER:{tname}_START={starts}, END={ends}.")
        latex_hits = find_inline_latex(txt)
        if latex_hits:
            global_errors.append(f"INLINE_LATEX_IN_BLUEPRINT ({fn}): {latex_hits} — gunakan Unicode polos (→, ⇒, ≥, ≤, >).")
        acad_stripped = TIER_ACAD_TAG_RE.sub("", TIER_PROD_BLOCK_RE.sub("", txt))
        acad_leaks = [label for label, pat in ACADEMIC_BLUEPRINT_FORBIDDEN_PATTERNS if pat.search(acad_stripped)]
        if acad_leaks:
            global_errors.append(
                f"ACADEMIC_TIER_LEAK_IN_BLUEPRINT ({fn}): Ditemukan frasa khusus production {acad_leaks} setelah strip blok TIER:PRODUCTION."
            )

    ref_dir = os.path.join(bp_dir, "references")
    if os.path.isdir(ref_dir):
        for fn in sorted(os.listdir(ref_dir)):
            fp = os.path.join(ref_dir, fn)
            if os.path.isfile(fp) and fn.endswith(".md"):
                txt = open(fp, "r", encoding="utf-8", errors="replace").read()
                latex_hits = find_inline_latex(txt)
                if latex_hits:
                    global_errors.append(f"INLINE_LATEX_IN_BLUEPRINT (references/{fn}): {latex_hits} — gunakan Unicode polos (→, ⇒, ≥, ≤, >).")
                if fn in ("ticket_variants_academic.md", "review_handoff_package.md"):
                    ref_leaks = [label for label, pat in ACADEMIC_BLUEPRINT_FORBIDDEN_PATTERNS if pat.search(txt)]
                    if ref_leaks:
                        global_errors.append(
                            f"ACADEMIC_TIER_LEAK_IN_BLUEPRINT (references/{fn}): Ditemukan frasa khusus production {ref_leaks}."
                        )

    practice_bp_dir = os.path.join(bp_dir, "practice")
    if os.path.isdir(practice_bp_dir):
        for fn in sorted(os.listdir(practice_bp_dir)):
            if not fn.endswith(".template.md"):
                continue
            fp = os.path.join(practice_bp_dir, fn)
            txt = open(fp, "r", encoding="utf-8", errors="replace").read()
            latex_hits = find_inline_latex(txt)
            if latex_hits:
                global_errors.append(f"INLINE_LATEX_IN_BLUEPRINT (practice/{fn}): {latex_hits} — gunakan Unicode polos (→, ⇒, ≥, ≤, >).")
            if fn in PRACTICE_NON_AGENT_TEMPLATES:
                continue
            if fn in PRACTICE_RULE_BLUEPRINT_NAMES:
                results.append(check_rule_file(fp, check_placeholders=False))
            else:
                results.append(check_skill_file(fp, check_placeholders=False))

    total_errors = len(global_errors) + sum(len(r["errors"]) for r in results)
    return {
        "ok": total_errors == 0,
        "mode": "blueprint",
        "always_on_est_tokens": always_on_tokens,
        "checked_files": len(results),
        "global_errors": global_errors,
        "results": results,
    }


def is_mcp_config_gitignored(gitignore_path):
    """Periksa apakah .agents/mcp_config.json sudah dilindungi oleh .gitignore."""
    if not os.path.isfile(gitignore_path):
        return False
    text = open(gitignore_path, "r", encoding="utf-8", errors="replace").read().lstrip("\ufeff")
    ignored = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        negated = line.startswith("!")
        pat = line[1:].strip() if negated else line
        if pat.startswith("./"):
            pat = pat[2:]
        pat = pat.lstrip("/")
        if pat in (".agents/mcp_config.json", "mcp_config.json", ".agents", ".agents/"):
            ignored = not negated
    return ignored


def validate_project(target_root):
    rules_dir = os.path.join(target_root, ".agents", "rules")
    skills_dir = os.path.join(target_root, ".agents", "skills")
    results = []
    global_errors = []
    global_warnings = []

    if not os.path.isdir(rules_dir):
        global_errors.append(f"RULES_DIR_NOT_FOUND: {rules_dir}")
    else:
        for entry in sorted(os.listdir(rules_dir)):
            full = os.path.join(rules_dir, entry)
            if os.path.isdir(full):
                # Cek apakah ada .md bersarang (diabaikan Antigravity flat scan!)
                for dp, _, fns in os.walk(full):
                    for fn in fns:
                        if fn.endswith(".md"):
                            global_errors.append(f"NESTED_RULE_IGNORED_BY_AGY: {os.path.join(dp, fn)} (Antigravity hanya memindai 1 level di .agents/rules/*.md).")
            elif entry.endswith(".md"):
                results.append(check_rule_file(full, check_placeholders=True))

    if os.path.isdir(skills_dir):
        for entry in sorted(os.listdir(skills_dir)):
            sk_md = os.path.join(skills_dir, entry, "SKILL.md")
            if os.path.isfile(sk_md):
                results.append(check_skill_file(sk_md, check_placeholders=True))

    always_on_tokens = sum(r["est_tokens"] for r in results if r["kind"] == "rule" and r["trigger"] == "always_on")
    if always_on_tokens > MAX_ALWAYS_ON_TOKENS:
        global_errors.append(f"ALWAYS_ON_BUDGET_EXCEEDED: Estimasi ~{always_on_tokens} token > batas {MAX_ALWAYS_ON_TOKENS}.")
    elif always_on_tokens > WARN_ALWAYS_ON_TOKENS:
        global_warnings.append(f"ALWAYS_ON_BUDGET_HIGH: Estimasi ~{always_on_tokens} token mendekati batas {MAX_ALWAYS_ON_TOKENS}.")

    manifest_path = os.path.join(target_root, ".agents", "forge_manifest.json")
    rigor_tier = None
    if os.path.isfile(manifest_path):
        try:
            rigor_tier = (json.load(open(manifest_path, "r", encoding="utf-8")).get("rigor_tier") or "").strip().lower() or None
        except Exception:
            rigor_tier = None

    mcp_config_path = os.path.join(target_root, ".agents", "mcp_config.json")
    mcp_example_path = os.path.join(target_root, ".agents", "mcp_config.example.json")
    gitignore_path = os.path.join(target_root, ".gitignore")
    mcp_gitignored = is_mcp_config_gitignored(gitignore_path)
    if not mcp_gitignored:
        if os.path.isfile(mcp_config_path):
            global_errors.append(
                "MCP_CONFIG_NOT_GITIGNORED: '.agents/mcp_config.json' ada di disk tetapi BELUM terdaftar di '.gitignore' "
                "(berisiko membocorkan PAT/kredensial MCP ke GitHub Push Protection). Tambahkan '.agents/mcp_config.json' ke '.gitignore'."
            )
        elif rigor_tier != "practice":
            global_warnings.append(
                "MCP_CONFIG_NOT_GITIGNORED: '.agents/mcp_config.json' belum terdaftar di '.gitignore'. "
                "Jalankan render_constitution.py atau tambahkan '.agents/mcp_config.json' ke '.gitignore' sebagai jaring pengaman."
            )

    if os.path.isfile(mcp_example_path):
        example_text = open(mcp_example_path, "r", encoding="utf-8", errors="replace").read()
        leaks = find_secret_leaks(example_text)
        if leaks:
            global_errors.append(
                f"SECRET_LEAK_IN_MCP_EXAMPLE: Terdeteksi pola rahasia nyata ({', '.join(leaks)}) di '.agents/mcp_config.example.json'! "
                "Ganti dengan placeholder (mis. '<YOUR_GITHUB_PAT>') dan simpan token asli HANYA di config global '~/.gemini/config/mcp_config.json'."
            )

    # 5. Validasi konsistensi tier jika forge_manifest.json menetapkan rigor_tier
    if rigor_tier == "practice":
        practice_guard = ".agents/skills/practice-cek/scripts/practice_code_guard.py"
        if not os.path.isfile(os.path.join(target_root, practice_guard)):
            global_warnings.append(
                f"MISSING_PRACTICE_ASSET: '{practice_guard}' belum ada pada proyek 'practice' (jalankan copy_static_assets.py / /forge-update)."
            )
        for stale_rule in ("MASTER_RULES.md", "PERSONA_MENTOR.md", "META_RULES.md", "ARCHITECTURE.md", "DESIGN.md", "GIT_WORKFLOW.md", "MENTOR_ENTRY.md"):
            if os.path.isfile(os.path.join(rules_dir, stale_rule)):
                global_warnings.append(
                    f"STALE_NON_PRACTICE_ASSET: '.agents/rules/{stale_rule}' masih ada pada proyek 'practice' (jalankan render_constitution.py --tier practice)."
                )
        if os.path.isdir(skills_dir):
            for sk_entry in sorted(os.listdir(skills_dir)):
                if sk_entry.startswith("project-") or sk_entry.startswith("entry-"):
                    global_warnings.append(
                        f"STALE_NON_PRACTICE_ASSET: '.agents/skills/{sk_entry}' masih ada pada proyek 'practice'."
                    )

    if rigor_tier == "academic":
        prod_only_files = [
            ".agents/skills/project-feature-spec/references/ticket_variants.md",
            ".agents/skills/project-plan/references/adversarial_review_lens.md",
            ".agents/skills/project-review/references/adversarial_review_lens.md",
            ".agents/skills/project-review/references/review_api_checklist.md",
            ".agents/skills/project-review/scripts/api_scorecard.py",
        ]
        for rel in prod_only_files:
            if os.path.isfile(os.path.join(target_root, rel)):
                global_warnings.append(
                    f"STALE_PRODUCTION_ASSET_IN_ACADEMIC: '{rel}' masih ada di disk pada proyek 'academic' (jalankan copy_static_assets.py untuk pruning otomatis)."
                )
        for sk_name, forbidden_ref in [
            ("project-feature-spec", "references/ticket_variants.md"),
            ("project-plan", "adversarial_review_lens.md"),
            ("project-review", "adversarial_review_lens.md"),
            ("project-review", "review_api_checklist.md"),
        ]:
            sk_path = os.path.join(skills_dir, sk_name, "SKILL.md")
            if os.path.isfile(sk_path):
                sk_txt = open(sk_path, "r", encoding="utf-8", errors="replace").read()
                if forbidden_ref in sk_txt:
                    global_errors.append(
                        f"ORPHAN_PRODUCTION_REF_IN_ACADEMIC: '{sk_name}/SKILL.md' masih merujuk '{forbidden_ref}'."
                    )
        acad_required_assets = [
            ".agents/skills/project-feature-spec/references/ticket_variants_academic.md",
            ".agents/skills/project-review/scripts/academic_complexity_guard.py",
        ]
        for rel in acad_required_assets:
            if not os.path.isfile(os.path.join(target_root, rel)):
                global_warnings.append(
                    f"MISSING_ACADEMIC_ASSET: '{rel}' belum ada pada proyek 'academic' (jalankan copy_static_assets.py atau /forge-update)."
                )

    total_errors = len(global_errors) + sum(len(r["errors"]) for r in results)
    return {
        "ok": total_errors == 0,
        "mode": "project",
        "always_on_est_tokens": always_on_tokens,
        "mcp_config_gitignored": mcp_gitignored,
        "checked_files": len(results),
        "global_errors": global_errors,
        "global_warnings": global_warnings,
        "results": results,
    }


def main():
    parser = argparse.ArgumentParser(description="FORGE Antigravity Constitution 8-Invariant Validator (Stdlib Only).")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--target-root", help="Validasi proyek mahasiswa (.agents/rules/*.md & .agents/skills/*/SKILL.md)")
    group.add_argument("--blueprint-mode", action="store_true", help="Validasi seluruh template di direktori blueprints/ repo FORGE")
    parser.add_argument("--forge-root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")),
                        help="Path root repositori FORGE (untuk --blueprint-mode)")
    parser.add_argument("--json", action="store_true", help="Output format JSON")
    args = parser.parse_args()

    report = validate_blueprints(args.forge_root) if args.blueprint_mode else validate_project(args.target_root)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        sys.exit(0 if report["ok"] else 1)

    verdict = "✅ PASS — 100% ANTIGRAVITY COMPLIANT" if report["ok"] else "❌ FAIL — DITEMUKAN CACAT KONSTITUSI"
    print(f"**Vonis Validasi Konstitusi ({report['mode'].upper()}): {verdict}**")
    print(f"- Total Berkas Diperiksa: {report['checked_files']} | Estimasi `always_on`: ~{report['always_on_est_tokens']} / {MAX_ALWAYS_ON_TOKENS} token\n")
    for ge in report.get("global_errors", []):
        print(f"🚨 [GLOBAL ERROR] {ge}")
    for gw in report.get("global_warnings", []):
        print(f"⚠️  [GLOBAL WARN] {gw}")
    for r in report["results"]:
        icon = "✅" if not r["errors"] else "❌"
        rel = os.path.basename(r["file"]) if report["mode"] == "blueprint" else os.path.relpath(r["file"], args.target_root)
        print(f"  - {icon} [{r['kind'].upper():5s} | {str(r['trigger']):14s}] `{rel}` ({r['bytes']} B)")
        for e in r["errors"]:
            print(f"      🚨 {e}")
        for w in r["warnings"]:
            print(f"      ⚠️  {w}")

    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
