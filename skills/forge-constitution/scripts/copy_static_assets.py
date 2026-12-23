#!/usr/bin/env python3
"""
copy_static_assets.py
Deterministik Lossless Asset Copier dengan Verifikasi SHA-256 (Stdlib Only)
Bagian dari FORGE Constitution Engine - Standard Library murni (sys, os, shutil, hashlib, json, argparse).

Kegunaan:
Menyalin berkas statis murni (`blueprints/references/*.md` dan `skills/forge-constitution/scripts/*.py`)
dari repositori global FORGE ke proyek target secara 100% bit-for-bit lossless (menggunakan OS filesystem copy
`shutil.copy2` + verifikasi hash `SHA-256`) agar AI TIDAK PERNAH mengetik ulang file statis via `write_file`
yang rawan terkena LLM summarization bias.

Contoh Pemakaian:
  python copy_static_assets.py --forge-root "/path/to/FORGE" --target-root "." --profile fullstack
  python copy_static_assets.py --forge-root "/path/to/FORGE" --target-root "." --profile fe
  python copy_static_assets.py --forge-root "/path/to/FORGE" --target-root "." --profile be
"""

import argparse
import hashlib
import json
import os
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Pemetaan aset statis: (relatif terhadap FORGE root, relatif terhadap proyek target, kondisi stack, kondisi tier)
# Kondisi stack: "all", "fe", "be", "db"
# Kondisi tier: "all", "production", "academic"
ASSET_MANIFEST = [
    # /feature-spec references & scripts
    ("blueprints/references/dual_track_protocol.md", ".agents/skills/project-feature-spec/references/dual_track_protocol.md", "all", "all"),
    ("blueprints/references/ticket_variants.md", ".agents/skills/project-feature-spec/references/ticket_variants.md", "all", "production"),
    ("blueprints/references/ticket_variants_academic.md", ".agents/skills/project-feature-spec/references/ticket_variants_academic.md", "all", "academic"),
    ("blueprints/references/anti_patterns.md", ".agents/skills/project-feature-spec/references/anti_patterns.md", "all", "all"),
    ("skills/forge-constitution/scripts/check_forge_update.py", ".agents/skills/project-feature-spec/scripts/check_forge_update.py", "all", "all"),

    # /design-review references (Wajib semua proyek)
    ("blueprints/references/design_review_cards.md", ".agents/skills/project-design-review/references/design_review_cards.md", "all", "all"),

    # /plan references (Swappable by tier)
    ("blueprints/references/adversarial_review_lens.md", ".agents/skills/project-plan/references/adversarial_review_lens.md", "all", "production"),
    ("blueprints/references/pedagogy_review_lens.md", ".agents/skills/project-plan/references/pedagogy_review_lens.md", "all", "academic"),
    ("blueprints/references/database_design_checklist.md", ".agents/skills/project-plan/references/database_design_checklist.md", "db", "production"),

    # /review references & scripts
    ("blueprints/references/review_handoff_package.md", ".agents/skills/project-review/references/review_handoff_package.md", "all", "all"),
    ("blueprints/references/adversarial_review_lens.md", ".agents/skills/project-review/references/adversarial_review_lens.md", "all", "production"),
    ("blueprints/references/pedagogy_review_lens.md", ".agents/skills/project-review/references/pedagogy_review_lens.md", "all", "academic"),
    ("skills/forge-constitution/scripts/academic_complexity_guard.py", ".agents/skills/project-review/scripts/academic_complexity_guard.py", "all", "academic"),
    ("skills/forge-constitution/scripts/classify_blast_radius.py", ".agents/skills/project-review/scripts/classify_blast_radius.py", "all", "all"),

    # /review FE/Fullstack assets
    ("blueprints/references/review_visual_gate.md", ".agents/skills/project-review/references/review_visual_gate.md", "fe", "all"),
    ("skills/forge-constitution/scripts/finish_lint.py", ".agents/skills/project-review/scripts/finish_lint.py", "fe", "all"),
    ("skills/forge-constitution/scripts/state_matrix_checker.py", ".agents/skills/project-review/scripts/state_matrix_checker.py", "fe", "all"),

    # /review BE/Fullstack assets (OpenAPI Gate — khusus production)
    ("blueprints/references/review_api_checklist.md", ".agents/skills/project-review/references/review_api_checklist.md", "be", "production"),
    ("skills/forge-constitution/scripts/api_linter.py", ".agents/skills/project-review/scripts/api_linter.py", "be", "production"),
    ("skills/forge-constitution/scripts/breaking_change_detector.py", ".agents/skills/project-review/scripts/breaking_change_detector.py", "be", "production"),
    ("skills/forge-constitution/scripts/api_scorecard.py", ".agents/skills/project-review/scripts/api_scorecard.py", "be", "production"),

    # /ship scripts (Wajib semua proyek)
    ("skills/forge-constitution/scripts/changelog_generator.py", ".agents/skills/project-ship/scripts/changelog_generator.py", "all", "all"),

    # /prototype FE/Fullstack assets
    ("blueprints/references/anti_slop_design_guide.md", ".agents/skills/project-prototype/references/anti_slop_design_guide.md", "fe", "all"),
    ("skills/forge-constitution/scripts/design_token_generator.py", ".agents/skills/project-prototype/scripts/design_token_generator.py", "fe", "all"),
    ("skills/forge-constitution/scripts/finish_lint.py", ".agents/skills/project-prototype/scripts/finish_lint.py", "fe", "all"),
    ("skills/forge-constitution/scripts/state_matrix_checker.py", ".agents/skills/project-prototype/scripts/state_matrix_checker.py", "fe", "all"),
]

PRACTICE_ASSET_MANIFEST = [
    ("skills/forge-constitution/scripts/practice_code_guard.py", ".agents/skills/practice-cek/scripts/practice_code_guard.py", "all", "practice"),
]

VALID_TIERS = ("practice", "academic", "production")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def active_tags(profile, has_db):
    tags = {"all"}
    if profile == "fe":
        tags.add("fe")
    elif profile == "be":
        tags.add("be")
        tags.add("db")
    elif profile == "fullstack":
        tags.update({"fe", "be", "db"})
    if has_db:
        tags.add("db")
    return tags


def resolve_tier(target_root, cli_tier=None):
    if cli_tier:
        tier = cli_tier.strip().lower()
    else:
        tier = "production"
        mpath = os.path.join(target_root, ".agents", "forge_manifest.json")
        if os.path.isfile(mpath):
            try:
                data = json.load(open(mpath, "r", encoding="utf-8"))
                if data.get("rigor_tier"):
                    tier = str(data["rigor_tier"]).strip().lower()
            except Exception:
                pass
    if tier not in VALID_TIERS:
        raise ValueError(f"INVALID_RIGOR_TIER: '{tier}' (wajib salah satu dari {VALID_TIERS})")
    return tier


def copy_assets(forge_root, target_root, profile, has_db, dry_run=False, cli_tier=None):
    tier = resolve_tier(target_root, cli_tier)
    tags = active_tags(profile, has_db)
    results = []
    pruned = []
    errors = []

    if tier == "practice":
        for src_rel, dst_rel, tag, tier_tag in PRACTICE_ASSET_MANIFEST:
            src = os.path.join(forge_root, src_rel)
            dst = os.path.join(target_root, dst_rel)
            if not os.path.isfile(src):
                errors.append(f"SOURCE_NOT_FOUND: {src}")
                continue
            src_hash = sha256_file(src)
            if dry_run:
                results.append({"file": dst_rel, "status": "DRY_RUN", "sha256": src_hash[:16]})
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            dst_hash = sha256_file(dst)
            if src_hash != dst_hash:
                errors.append(f"SHA256_MISMATCH: {dst_rel}")
            else:
                results.append({"file": dst_rel, "status": "SHA256_VERIFIED", "bytes": os.path.getsize(dst), "sha256": dst_hash[:16]})

        # Bersihkan seluruh aset academic/production bila ada (mis. saat berpindah ke tier practice)
        for _, dst_rel, _, _ in ASSET_MANIFEST:
            dst = os.path.join(target_root, dst_rel)
            if os.path.isfile(dst):
                if not dry_run:
                    os.remove(dst)
                pruned.append(dst_rel)

        return {"ok": len(errors) == 0, "profile": profile, "tier": tier, "copied": len(results), "results": results, "pruned": pruned, "errors": errors}

    # Bersihkan aset khusus practice jika beralih ke academic/production
    for _, dst_rel, _, _ in PRACTICE_ASSET_MANIFEST:
        dst = os.path.join(target_root, dst_rel)
        if os.path.isfile(dst):
            if not dry_run:
                os.remove(dst)
            pruned.append(dst_rel)

    for src_rel, dst_rel, tag, tier_tag in ASSET_MANIFEST:
        dst = os.path.join(target_root, dst_rel)
        if tag not in tags or tier_tag not in ("all", tier):
            # Bersihkan aset statis milik tier lawan jika ada (misal saat switch tier di /forge-update)
            if tier_tag != "all" and tier_tag != tier and os.path.isfile(dst):
                if not dry_run:
                    os.remove(dst)
                pruned.append(dst_rel)
            continue
        src = os.path.join(forge_root, src_rel)

        if not os.path.isfile(src):
            errors.append(f"SOURCE_NOT_FOUND: {src}")
            continue

        src_hash = sha256_file(src)
        if dry_run:
            results.append({"file": dst_rel, "status": "DRY_RUN", "sha256": src_hash[:16]})
            continue

        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        dst_hash = sha256_file(dst)

        if src_hash != dst_hash:
            errors.append(f"SHA256_MISMATCH: {dst_rel}")
        else:
            results.append({"file": dst_rel, "status": "SHA256_VERIFIED", "bytes": os.path.getsize(dst), "sha256": dst_hash[:16]})

    # Salin juga folder opsional blueprints/references/upstream/ ke /prototype jika ada (profil FE/Fullstack)
    upstream_dir = os.path.join(forge_root, "blueprints", "references", "upstream")
    if "fe" in tags and os.path.isdir(upstream_dir):
        for fname in sorted(os.listdir(upstream_dir)):
            src = os.path.join(upstream_dir, fname)
            if not os.path.isfile(src):
                continue
            dst_rel = f".agents/skills/project-prototype/references/upstream/{fname}"
            dst = os.path.join(target_root, dst_rel)
            src_hash = sha256_file(src)
            if dry_run:
                results.append({"file": dst_rel, "status": "DRY_RUN", "sha256": src_hash[:16]})
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            dst_hash = sha256_file(dst)
            if src_hash != dst_hash:
                errors.append(f"SHA256_MISMATCH: {dst_rel}")
            else:
                results.append({"file": dst_rel, "status": "SHA256_VERIFIED", "bytes": os.path.getsize(dst), "sha256": dst_hash[:16]})

    return {"ok": len(errors) == 0, "profile": profile, "tier": tier, "copied": len(results), "results": results, "pruned": pruned, "errors": errors}


def main():
    parser = argparse.ArgumentParser(description="Lossless SHA-256 verified copier for FORGE static references & scripts.")
    parser.add_argument("--forge-root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")),
                        help="Path ke root direktori repositori FORGE global")
    parser.add_argument("--target-root", required=True, help="Path ke root direktori proyek target")
    parser.add_argument("--profile", choices=["fe", "be", "fullstack", "minimal"], default="minimal",
                        help="Profil stack proyek: fe (Frontend statis), be (Pure Backend), fullstack, atau minimal (default: minimal)")
    parser.add_argument("--tier", choices=list(VALID_TIERS), default=None,
                        help="Tier kompleksitas konstitusi: practice, academic, atau production (default: baca forge_manifest.json)")
    parser.add_argument("--has-db", action="store_true", help="Paksa salin checklist DB (otomatis aktif pada be/fullstack)")
    parser.add_argument("--dry-run", action="store_true", help="Pratinjau daftar file yang akan disalin tanpa menulis ke disk")
    parser.add_argument("--json", action="store_true", help="Output dalam format JSON")
    args = parser.parse_args()

    try:
        report = copy_assets(args.forge_root, args.target_root, args.profile, args.has_db, args.dry_run, args.tier)
    except ValueError as e:
        report = {"ok": False, "profile": args.profile, "tier": args.tier, "copied": 0, "results": [], "pruned": [], "errors": [str(e)]}

    if args.json:
        print(json.dumps(report, indent=2))
        sys.exit(0 if report["ok"] else 1)

    status_label = "✅ 100% LOSSLESS SHA-256 VERIFIED" if report["ok"] else "❌ GAGAL / MISMATCH"
    tier_lbl = str(report.get("tier") or "unknown").upper()
    print(f"**Vonis Penyalinan Aset Statis ({args.profile.upper()} | TIER: {tier_lbl}): {status_label}**")
    print(f"- Total Berkas Diproses: {report['copied']}\n")
    for item in report["results"]:
        print(f"  - [{item['status']}] `{item['file']}` (sha256: `{item['sha256']}...`)")
    if report.get("pruned"):
        plbl = "WOULD_PRUNE" if args.dry_run else "PRUNED_OTHER_TIER"
        print("\n🧹 **Pembersihan Aset Tier Lawan:**")
        for p in report["pruned"]:
            print(f"  - [{plbl}] `{p}`")
    if report["errors"]:
        print("\n🚨 **Errors:**")
        for err in report["errors"]:
            print(f"  - {err}")
    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
