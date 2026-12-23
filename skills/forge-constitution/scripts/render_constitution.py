#!/usr/bin/env python3
"""
render_constitution.py
Deterministik Blueprint Renderer Engine untuk FORGE Constitution (Pure Stdlib, 0 pip install).

Kegunaan:
Merender seluruh berkas konstitusi (`.agents/rules/*.md` dan `.agents/skills/*/SKILL.md`)
dari `blueprints/*.template.md` menggunakan `.agents/forge_manifest.json` secara:
1. 100% Verbatim Lossless pada seluruh zona statis (0% LLM summarization bias / truncation).
2. Otomatis memelihara indentasi Markdown saat menyuntikkan blok `<!-- GENERATION_DIRECTIVE: ... -->`.
3. Otomatis mempreservasi zona kustom lokal (`ADR_LOG`, `DDR_LOG`) saat mode `--update` (`/forge-update`).
4. 100% bebas UTF-8 BOM, 100% menghormati Strict Official YAML Frontmatter pada `.agents/rules/*.md`.
5. Fail-Fast: menolak menulis ke disk jika ada variabel `dna` atau `directives` yang hilang/kosong.
6. Secret Hygiene Guard: otomatis menambahkan `.agents/mcp_config.json` ke `.gitignore` proyek target (idempoten) agar PAT/kredensial lokal tidak ter-commit ke Git.

Contoh Pemakaian:
  python render_constitution.py --target-root "." --profile fullstack
  python render_constitution.py --target-root "." --profile fe --dry-run
  python render_constitution.py --target-root "." --profile be --update --only master_rules.template.md review.template.md
"""

import argparse
import datetime
import json
import os
import re
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Pemetaan lengkap 18 blueprint -> (path target lokal, tag profil, jenis)
# Tag profil: "all" (semua proyek), "fe" (khusus fe & fullstack)
BLUEPRINT_MAP = [
    ("00-router.template.md", ".agents/rules/00-router.md", "all", "rule"),
    ("master_rules.template.md", ".agents/rules/MASTER_RULES.md", "all", "rule"),
    ("persona_mentor.template.md", ".agents/rules/PERSONA_MENTOR.md", "all", "rule"),
    ("meta_rules.template.md", ".agents/rules/META_RULES.md", "all", "rule"),
    ("architecture.template.md", ".agents/rules/ARCHITECTURE.md", "all", "rule"),
    ("design.template.md", ".agents/rules/DESIGN.md", "fe", "rule"),
    ("git_workflow.template.md", ".agents/rules/GIT_WORKFLOW.md", "all", "rule"),
    ("feature-spec.template.md", ".agents/skills/project-feature-spec/SKILL.md", "all", "skill"),
    ("design-review.template.md", ".agents/skills/project-design-review/SKILL.md", "all", "skill"),
    ("plan.template.md", ".agents/skills/project-plan/SKILL.md", "all", "skill"),
    ("prototype.template.md", ".agents/skills/project-prototype/SKILL.md", "fe", "skill"),
    ("tdd.template.md", ".agents/skills/project-tdd/SKILL.md", "all", "skill"),
    ("execute.template.md", ".agents/skills/project-execute/SKILL.md", "all", "skill"),
    ("review.template.md", ".agents/skills/project-review/SKILL.md", "all", "skill"),
    ("debug.template.md", ".agents/skills/project-debug/SKILL.md", "all", "skill"),
    ("epic_persistence.template.md", ".agents/skills/project-epic-persistence/SKILL.md", "all", "skill"),
    ("explore.template.md", ".agents/skills/project-explore/SKILL.md", "all", "skill"),
    ("ship.template.md", ".agents/skills/project-ship/SKILL.md", "all", "skill"),
]

# Pemetaan khusus tier `practice` (Guided Manual-Typing — 3 Rules tipis + 4 Skills mikro + Jalur B Web Tutor)
PRACTICE_BLUEPRINT_MAP = [
    ("practice/00-router.template.md", ".agents/rules/00-router.md", "all", "rule"),
    ("practice/mentor_practice.template.md", ".agents/rules/MENTOR_PRACTICE.md", "all", "rule"),
    ("practice/project_contract.template.md", ".agents/rules/PROJECT_CONTRACT.md", "all", "rule"),
    ("practice/step.template.md", ".agents/skills/practice-step/SKILL.md", "all", "skill"),
    ("practice/cek.template.md", ".agents/skills/practice-cek/SKILL.md", "all", "skill"),
    ("practice/debug.template.md", ".agents/skills/practice-debug/SKILL.md", "all", "skill"),
    ("practice/simulasi.template.md", ".agents/skills/practice-simulasi/SKILL.md", "all", "skill"),
]
PRACTICE_WEB_PROMPT_BP = "practice/prompt_tutor_web.template.md"

NON_PRACTICE_RULES = [
    ".agents/rules/MASTER_RULES.md",
    ".agents/rules/PERSONA_MENTOR.md",
    ".agents/rules/META_RULES.md",
    ".agents/rules/ARCHITECTURE.md",
    ".agents/rules/DESIGN.md",
    ".agents/rules/GIT_WORKFLOW.md",
    ".agents/rules/MENTOR_ENTRY.md",
]
NON_PRACTICE_SKILL_DIRS = [
    ".agents/skills/project-feature-spec",
    ".agents/skills/project-design-review",
    ".agents/skills/project-plan",
    ".agents/skills/project-prototype",
    ".agents/skills/project-tdd",
    ".agents/skills/project-execute",
    ".agents/skills/project-review",
    ".agents/skills/project-debug",
    ".agents/skills/project-epic-persistence",
    ".agents/skills/project-explore",
    ".agents/skills/project-ship",
    ".agents/skills/entry-step",
    ".agents/skills/entry-cek",
    ".agents/skills/entry-debug",
    ".agents/skills/entry-simulasi",
]
PRACTICE_ONLY_RULES = [
    ".agents/rules/MENTOR_PRACTICE.md",
    ".agents/rules/MENTOR_ENTRY.md",
    ".agents/rules/PROJECT_CONTRACT.md",
]
PRACTICE_ONLY_SKILL_DIRS = [
    ".agents/skills/practice-step",
    ".agents/skills/practice-cek",
    ".agents/skills/practice-debug",
    ".agents/skills/practice-simulasi",
    ".agents/skills/entry-step",
    ".agents/skills/entry-cek",
    ".agents/skills/entry-debug",
    ".agents/skills/entry-simulasi",
]

# Alias migrasi v2.x -> v3.0.0 agar --only dari rilis lama tetap terselesaikan mulus
LEGACY_BLUEPRINT_ALIASES = {
    "edeate.template.md": "feature-spec.template.md",
    "grill-me.template.md": "design-review.template.md",
    "audit.template.md": "review.template.md",
}

# Folder skill legacy v2.x yang otomatis dibersihkan saat --update ke v3.0.0 (cegah skill ganda)
LEGACY_SKILL_DIRS = [
    ".agents/skills/project-edeate",
    ".agents/skills/project-grill-me",
    ".agents/skills/project-audit",
]

PRESERVED_ZONES = {
    "architecture.template.md": [("<!-- ADR_LOG_START -->", "<!-- ADR_LOG_END -->")],
    "design.template.md": [("<!-- DDR_LOG_START -->", "<!-- DDR_LOG_END -->")],
}

VALID_TIERS = ("practice", "academic", "production")
TIER_BLOCK_RE = re.compile(
    r"<!--\s*TIER:(ACADEMIC|PRODUCTION)_START\s*-->(.*?)<!--\s*TIER:\1_END\s*-->",
    re.DOTALL,
)
DIRECTIVE_RE = re.compile(
    r"(?m)^([ \t]*)<!--\s*GENERATION_DIRECTIVE:\s*([A-Z0-9_]+)\b.*?-->",
    re.DOTALL,
)
VAR_RE = re.compile(r"\{\{([A-Z0-9_]+)\}\}")
MCP_CONFIG_GITIGNORE_ENTRY = ".agents/mcp_config.json"
MCP_CONFIG_GITIGNORE_COMMENT = "# FORGE: Lindungi kredensial lokal MCP (PAT, DB password, API key) dari commit Git"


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
        if pat in (MCP_CONFIG_GITIGNORE_ENTRY, "mcp_config.json", ".agents", ".agents/"):
            ignored = not negated
    return ignored


def ensure_gitignore_mcp_config(target_root, dry_run=False):
    """Tambahkan .agents/mcp_config.json ke .gitignore proyek target secara idempoten."""
    gitignore_path = os.path.join(target_root, ".gitignore")
    if os.path.isfile(gitignore_path):
        if is_mcp_config_gitignored(gitignore_path):
            return {"path": ".gitignore", "entry": MCP_CONFIG_GITIGNORE_ENTRY, "status": "ALREADY_PRESENT"}
        if dry_run:
            return {"path": ".gitignore", "entry": MCP_CONFIG_GITIGNORE_ENTRY, "status": "WOULD_ADD"}
        with open(gitignore_path, "r", encoding="utf-8", errors="replace", newline="") as f:
            raw = f.read()
        nl = "\r\n" if "\r\n" in raw else "\n"
        if not raw:
            prefix = ""
        elif raw.endswith(nl + nl) or raw.endswith("\n\n"):
            prefix = ""
        elif raw.endswith("\n") or raw.endswith("\r"):
            prefix = nl
        else:
            prefix = nl + nl
        addition = f"{prefix}{MCP_CONFIG_GITIGNORE_COMMENT}{nl}{MCP_CONFIG_GITIGNORE_ENTRY}{nl}"
        with open(gitignore_path, "w", encoding="utf-8", newline="") as f:
            f.write(raw + addition)
        return {"path": ".gitignore", "entry": MCP_CONFIG_GITIGNORE_ENTRY, "status": "ADDED"}

    if dry_run:
        return {"path": ".gitignore", "entry": MCP_CONFIG_GITIGNORE_ENTRY, "status": "WOULD_CREATE"}
    os.makedirs(target_root, exist_ok=True)
    with open(gitignore_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"{MCP_CONFIG_GITIGNORE_COMMENT}\n{MCP_CONFIG_GITIGNORE_ENTRY}\n")
    return {"path": ".gitignore", "entry": MCP_CONFIG_GITIGNORE_ENTRY, "status": "CREATED"}


def active_tags(profile):
    return {"all", "fe"} if profile in ("fe", "fullstack") else {"all"}


def indent_block(text, indent):
    text = text.strip("\r\n")
    if not indent:
        return text
    out = []
    for ln in text.splitlines():
        if ln.strip():
            # Jangan dobel-indent bila sudah dimulai dengan indent yang sama
            out.append(ln if ln.startswith(indent) else indent + ln)
        else:
            out.append("")
    return "\n".join(out)


def extract_zone(content, start_tag, end_tag):
    pattern = re.compile(re.escape(start_tag) + r"(.*?)" + re.escape(end_tag), re.DOTALL)
    m = pattern.search(content)
    return m.group(1) if m else None


def inject_zone(content, start_tag, end_tag, inner_text):
    pattern = re.compile(re.escape(start_tag) + r"(.*?)" + re.escape(end_tag), re.DOTALL)
    return pattern.sub(lambda _: f"{start_tag}{inner_text}{end_tag}", content, count=1)


def apply_update_timestamp(rendered, kind, updated_at):
    if kind == "rule":
        # Update komentar <!-- forge_meta: ... --> tepat di bawah YAML frontmatter (0 unknown YAML keys!)
        def _upd_meta(m):
            tag = m.group(0)
            if 'updated_at="' in tag:
                return re.sub(r'updated_at="[^"]*"', f'updated_at="{updated_at}"', tag)
            return tag.replace(" -->", f' updated_at="{updated_at}" -->')

        return re.sub(r"<!--\s*forge_meta:.*?-->", _upd_meta, rendered, count=1)
    else:
        # Untuk SKILL.md, sisipkan updated_at tepat di bawah forged_at pada frontmatter
        if re.search(r"^updated_at:", rendered, flags=re.M):
            return re.sub(r'^updated_at:.*$', f'updated_at: "{updated_at}"', rendered, count=1, flags=re.M)
        return re.sub(
            r'^(forged_at:\s*.*)$',
            lambda m: f'{m.group(1)}\nupdated_at: "{updated_at}"',
            rendered,
            count=1,
            flags=re.M,
        )


def resolve_tier(manifest, cli_tier=None):
    tier = (cli_tier or manifest.get("rigor_tier") or "production").strip().lower()
    if tier not in VALID_TIERS:
        raise ValueError(f"INVALID_RIGOR_TIER: '{tier}' (wajib salah satu dari {VALID_TIERS})")
    return tier


def apply_tier_blocks(content, tier):
    """Pertahankan blok milik tier aktif (tanpa tag pembungkus) dan hapus blok tier lawan secara fisik."""
    active_label = tier.upper()

    def _repl(match):
        label = match.group(1)
        inner = match.group(2)
        if label == active_label:
            return inner.strip("\r\n")
        return ""

    out = TIER_BLOCK_RE.sub(_repl, content)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out


def render_single(bp_name, bp_path, dst_path, kind, manifest, global_version, update_mode, today, tier="production"):
    template = open(bp_path, "r", encoding="utf-8").read().replace("\r\n", "\n")
    template = apply_tier_blocks(template, tier)

    dna = manifest.get("dna") or {}
    directives = manifest.get("directives") or {}

    meta_vars = {
        "FORGE_VERSION": global_version or str(manifest.get("forge_version", "")),
        "FORGED_AT": str(manifest.get("forged_at") or today),
        "PROJECT_NAME": str(manifest.get("project_name") or ""),
    }

    missing_vars = []
    missing_dirs = []

    # 1. Substitusi blok <!-- GENERATION_DIRECTIVE: ... -->
    def _replace_dir(match):
        indent = match.group(1)
        dname = match.group(2)
        val = directives.get(dname)
        if val is None or not str(val).strip():
            missing_dirs.append(dname)
            return match.group(0)
        return indent_block(str(val), indent)

    rendered = DIRECTIVE_RE.sub(_replace_dir, template)

    # 2. Substitusi variabel {{VAR}}
    def _replace_var(match):
        vname = match.group(1)
        if vname in meta_vars:
            val = meta_vars[vname]
        else:
            val = dna.get(vname)
        if val is None or not str(val).strip():
            missing_vars.append(vname)
            return match.group(0)
        return str(val)

    rendered = VAR_RE.sub(_replace_var, rendered)

    # 3. Preservasi zona kustom (ADR_LOG / DDR_LOG) jika file tujuan sudah ada di disk
    preserved = []
    if os.path.isfile(dst_path) and bp_name in PRESERVED_ZONES:
        existing = open(dst_path, "r", encoding="utf-8", errors="replace").read().replace("\r\n", "\n")
        for start_tag, end_tag in PRESERVED_ZONES[bp_name]:
            inner = extract_zone(existing, start_tag, end_tag)
            if inner is not None and inner.strip():
                rendered = inject_zone(rendered, start_tag, end_tag, inner)
                preserved.append(start_tag.strip("<!- >"))

    # 4. Timestamp update bila mode --update
    if update_mode:
        rendered = apply_update_timestamp(rendered, kind, today)

    # Pastikan diakhiri newline tunggal
    if not rendered.endswith("\n"):
        rendered += "\n"

    return rendered, sorted(set(missing_vars)), sorted(set(missing_dirs)), preserved


def render_practice_web_prompts(forge_root, target_root, manifest, global_version, today, dry_run=False):
    """Render Jalur B (panduan/PROMPT_TUTOR_WEB.md atau panduan/<job.id>/PROMPT_TUTOR_WEB.md) dari manifest practice."""
    bp_path = os.path.join(forge_root, "blueprints", PRACTICE_WEB_PROMPT_BP)
    if not os.path.isfile(bp_path):
        return [], [{"blueprint": PRACTICE_WEB_PROMPT_BP, "error": f"BLUEPRINT_NOT_FOUND: {bp_path}"}]

    template = open(bp_path, "r", encoding="utf-8").read().replace("\r\n", "\n")
    dna = manifest.get("dna") or {}
    base_vars = {
        "FORGE_VERSION": global_version or str(manifest.get("forge_version", "")),
        "FORGED_AT": str(manifest.get("forged_at") or today),
        "PROJECT_NAME": str(manifest.get("project_name") or ""),
        "ALLOWED_STACK_AND_LIMITS": str(dna.get("ALLOWED_STACK_AND_LIMITS") or ""),
    }

    jobs = manifest.get("jobs")
    targets = []
    if isinstance(jobs, list) and len(jobs) > 0:
        for idx, job in enumerate(jobs, start=1):
            if not isinstance(job, dict):
                continue
            raw_id = str(job.get("id") or f"job-{idx}").strip()
            safe_id = re.sub(r"[^A-Za-z0-9._-]+", "-", raw_id).strip("-") or f"job-{idx}"
            targets.append((
                f"panduan/{safe_id}/PROMPT_TUTOR_WEB.md",
                {
                    **base_vars,
                    "JOB_TITLE": str(job.get("title") or f"Job {idx}").strip(),
                    "OWNED_FILES": str(job.get("owned_files") or "Lihat pembagian file pada BLUEPRINT.md").strip(),
                    "JOB_RULES_SUMMARY": str(job.get("rules_summary") or dna.get("BUSINESS_RULES_AND_SECURITY") or "").strip(),
                    "JOB_COMMIT_MAP": str(job.get("commit_map") or dna.get("PRE_TAGGED_COMMIT_MAP") or "").strip(),
                },
            ))
    else:
        targets.append((
            "panduan/PROMPT_TUTOR_WEB.md",
            {
                **base_vars,
                "JOB_TITLE": "Mandiri",
                "OWNED_FILES": "Seluruh berkas proyek sesuai BLUEPRINT.md",
                "JOB_RULES_SUMMARY": str(dna.get("BUSINESS_RULES_AND_SECURITY") or "").strip(),
                "JOB_COMMIT_MAP": str(dna.get("PRE_TAGGED_COMMIT_MAP") or "").strip(),
            },
        ))

    staged = []
    missing_report = []
    for dst_rel, vmap in targets:
        missing_vars = []

        def _repl(m):
            vn = m.group(1)
            val = vmap.get(vn)
            if val is None or not str(val).strip():
                missing_vars.append(vn)
                return m.group(0)
            return str(val)

        rendered = VAR_RE.sub(_repl, template)
        if not rendered.endswith("\n"):
            rendered += "\n"
        if missing_vars:
            missing_report.append({"blueprint": f"{PRACTICE_WEB_PROMPT_BP} -> {dst_rel}", "missing_dna": sorted(set(missing_vars)), "missing_directives": []})
        else:
            staged.append((PRACTICE_WEB_PROMPT_BP, dst_rel, os.path.join(target_root, dst_rel), "web_prompt", rendered, []))
    return staged, missing_report


def render_all(forge_root, target_root, profile, manifest_path=None, only=None, update_mode=False, dry_run=False, cli_tier=None):
    mpath = manifest_path or os.path.join(target_root, ".agents", "forge_manifest.json")
    if not os.path.isfile(mpath):
        return {"ok": False, "error": f"MANIFEST_NOT_FOUND: {mpath}", "rendered": [], "missing": []}

    try:
        manifest = json.load(open(mpath, "r", encoding="utf-8"))
    except json.JSONDecodeError as e:
        return {"ok": False, "error": f"MANIFEST_INVALID_JSON: {e}", "rendered": [], "missing": []}

    try:
        tier = resolve_tier(manifest, cli_tier)
    except ValueError as e:
        return {"ok": False, "error": str(e), "rendered": [], "missing": []}

    plugin_json = os.path.join(forge_root, "plugin.json")
    global_version = None
    if os.path.isfile(plugin_json):
        try:
            global_version = json.load(open(plugin_json, "r", encoding="utf-8")).get("version")
        except Exception:
            global_version = None

    tags = active_tags(profile)
    only_set = {LEGACY_BLUEPRINT_ALIASES.get(x, x) for x in only} if only else None
    today = datetime.date.today().isoformat()

    active_bp_map = PRACTICE_BLUEPRINT_MAP if tier == "practice" else BLUEPRINT_MAP

    staged = []
    missing_report = []

    for bp_name, dst_rel, tag, kind in active_bp_map:
        if tier != "practice" and tag not in tags:
            continue
        if only_set is not None and bp_name not in only_set:
            continue
        bp_path = os.path.join(forge_root, "blueprints", bp_name)
        dst_path = os.path.join(target_root, dst_rel)
        if not os.path.isfile(bp_path):
            missing_report.append({"blueprint": bp_name, "error": f"BLUEPRINT_NOT_FOUND: {bp_path}"})
            continue

        rendered, m_vars, m_dirs, preserved = render_single(
            bp_name, bp_path, dst_path, kind, manifest, global_version, update_mode, today, tier=tier
        )
        if m_vars or m_dirs:
            missing_report.append({
                "blueprint": bp_name,
                "missing_dna": m_vars,
                "missing_directives": m_dirs,
            })
        else:
            staged.append((bp_name, dst_rel, dst_path, kind, rendered, preserved))

    # Jalur B otomatis untuk tier `practice`: render panduan/PROMPT_TUTOR_WEB.md (atau per job)
    if tier == "practice" and (only_set is None or PRACTICE_WEB_PROMPT_BP in only_set):
        web_staged, web_missing = render_practice_web_prompts(
            forge_root, target_root, manifest, global_version, today, dry_run=dry_run
        )
        staged.extend(web_staged)
        missing_report.extend(web_missing)

    # Strict Fail-Fast: JANGAN menulis berkas setengah jadi jika ada variabel/directive kurang!
    if missing_report:
        return {
            "ok": False,
            "error": "MISSING_MANIFEST_FIELDS",
            "profile": profile,
            "missing": missing_report,
            "rendered": [],
        }

    results = []
    for bp_name, dst_rel, dst_path, kind, content, preserved in staged:
        if not dry_run:
            os.makedirs(os.path.dirname(dst_path), exist_ok=True)
            with open(dst_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
        results.append({
            "blueprint": bp_name,
            "target": dst_rel,
            "kind": kind,
            "bytes": len(content.encode("utf-8")),
            "preserved_zones": preserved,
            "status": "DRY_RUN" if dry_run else "RENDERED_LOSSLESS",
        })

    removed_legacy = []
    if update_mode:
        for rel_dir in LEGACY_SKILL_DIRS:
            abs_dir = os.path.join(target_root, rel_dir)
            if os.path.isdir(abs_dir):
                if not dry_run:
                    shutil.rmtree(abs_dir)
                removed_legacy.append(rel_dir)

    # Pembersihan otomatis rule/skill tier lawan bila terjadi perpindahan tier practice <-> academic/production
    if tier == "practice":
        for rel_f in NON_PRACTICE_RULES:
            abs_f = os.path.join(target_root, rel_f)
            if os.path.isfile(abs_f):
                if not dry_run:
                    os.remove(abs_f)
                removed_legacy.append(rel_f)
        for rel_d in NON_PRACTICE_SKILL_DIRS:
            abs_d = os.path.join(target_root, rel_d)
            if os.path.isdir(abs_d):
                if not dry_run:
                    shutil.rmtree(abs_d)
                removed_legacy.append(rel_d)
    else:
        for rel_f in PRACTICE_ONLY_RULES:
            abs_f = os.path.join(target_root, rel_f)
            if os.path.isfile(abs_f):
                if not dry_run:
                    os.remove(abs_f)
                removed_legacy.append(rel_f)
        for rel_d in PRACTICE_ONLY_SKILL_DIRS:
            abs_d = os.path.join(target_root, rel_d)
            if os.path.isdir(abs_d):
                if not dry_run:
                    shutil.rmtree(abs_d)
                removed_legacy.append(rel_d)

    gitignore_guard = None if tier == "practice" else ensure_gitignore_mcp_config(target_root, dry_run=dry_run)

    return {
        "ok": True,
        "profile": profile,
        "tier": tier,
        "version": global_version or manifest.get("forge_version"),
        "count": len(results),
        "rendered": results,
        "removed_legacy": removed_legacy,
        "gitignore_guard": gitignore_guard,
        "missing": [],
    }


def main():
    parser = argparse.ArgumentParser(
        description="FORGE Deterministic Blueprint Renderer (100% Verbatim Lossless, Pure Stdlib)."
    )
    parser.add_argument(
        "--forge-root",
        default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")),
        help="Path ke root direktori repositori FORGE global",
    )
    parser.add_argument("--target-root", required=True, help="Path ke root direktori proyek target")
    parser.add_argument(
        "--profile",
        choices=["fe", "be", "fullstack", "minimal"],
        default="minimal",
        help="Profil stack proyek: fe, be, fullstack, atau minimal (default: minimal; diabaikan pada tier practice)",
    )
    parser.add_argument(
        "--tier",
        choices=list(VALID_TIERS),
        default=None,
        help="Tier kompleksitas konstitusi: practice (Guided Manual-Typing), academic (ZPD/pedagogi), atau production (Enterprise). Default membaca manifest['rigor_tier'].",
    )
    parser.add_argument("--manifest", help="Path kustom ke forge_manifest.json (opsional)")
    parser.add_argument(
        "--only",
        nargs="+",
        help="Render hanya daftar nama blueprint tertentu (mis. untuk /forge-update Targeted Invalidation)",
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="Mode /forge-update: sisipkan timestamp updated_at secara aman & preservasi ADR/DDR log",
    )
    parser.add_argument("--dry-run", action="store_true", help="Validasi & simulasi render tanpa menulis ke disk")
    parser.add_argument("--json", action="store_true", help="Output format JSON")
    args = parser.parse_args()

    report = render_all(
        forge_root=args.forge_root,
        target_root=args.target_root,
        profile=args.profile,
        manifest_path=args.manifest,
        only=args.only,
        update_mode=args.update,
        dry_run=args.dry_run,
        cli_tier=args.tier,
    )

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
        sys.exit(0 if report["ok"] else 1)

    if not report["ok"]:
        print(f"**Vonis Render Konstitusi ({args.profile.upper()}): ❌ GAGAL ({report.get('error')})**\n")
        for m in report.get("missing", []):
            print(f"  - 🚨 `{m['blueprint']}`:")
            if m.get("error"):
                print(f"      {m['error']}")
            if m.get("missing_dna"):
                print(f"      DNA kurang: {m['missing_dna']}")
            if m.get("missing_directives"):
                print(f"      Directives kurang: {m['missing_directives']}")
        print("\n💡 Lengkapi entri di `.agents/forge_manifest.json` terlebih dahulu lalu jalankan ulang.")
        sys.exit(1)

    mode_lbl = "DRY-RUN" if args.dry_run else "100% LOSSLESS RENDERED"
    print(f"**Vonis Render Konstitusi ({args.profile.upper()} | TIER: {report['tier'].upper()} — FORGE v{report['version']}): ✅ {mode_lbl}**")
    print(f"- Total Berkas Dirender: {report['count']}\n")
    for item in report["rendered"]:
        pz = f" [preserved: {', '.join(item['preserved_zones'])}]" if item["preserved_zones"] else ""
        print(f"  - [{item['status']}] `{item['target']}` ({item['bytes']} B){pz}")
    if report.get("removed_legacy"):
        lbl = "WOULD_REMOVE_LEGACY" if args.dry_run else "REMOVED_LEGACY"
        print("\n🧹 **Pembersihan Folder Skill Legacy v2.x:**")
        for leg in report["removed_legacy"]:
            print(f"  - [{lbl}] `{leg}`")
    gg = report.get("gitignore_guard")
    if gg:
        print(f"\n🛡️ **Secret Hygiene Guard (`.gitignore`):**")
        print(f"  - [{gg['status']}] `{gg['entry']}` di `{gg['path']}`")
    sys.exit(0)


if __name__ == "__main__":
    main()
