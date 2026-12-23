#!/usr/bin/env python3
"""
validate_manifest.py
Deterministik Manifest & DNA Vault Validator (Stdlib Only)
Bagian dari FORGE Constitution Engine - Standard Library murni (sys, os, json).

Kegunaan:
Memvalidasi integritas brankas fisik `.agents/forge_manifest.json`:
1. Sintaks validitas JSON murni.
2. Keberadaan root keys wajib (`forge_version`, `project_name`, `dna`, `directives`).
3. Kelengkapan variabel DNA kunci proyek.
4. Verifikasi keberadaan file fisik konstitusi di folder `.agents/rules/`.
"""

import sys
import os
import json
import re

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REQUIRED_ROOT_KEYS = ['forge_version', 'project_name', 'dna', 'directives']
PRACTICE_REQUIRED_ROOT_KEYS = ['forge_version', 'project_name', 'rigor_tier', 'dna']
VALID_TIERS = ('practice', 'academic', 'production')

REQUIRED_PRACTICE_DNA_KEYS = [
    'TASK_SUMMARY',
    'ALLOWED_STACK_AND_LIMITS',
    'DB_AND_FILE_CONTRACT',
    'BUSINESS_RULES_AND_SECURITY',
    'PRE_TAGGED_COMMIT_MAP',
]

PRACTICE_CORE_CONSTITUTION_FILES = [
    '00-router.md',
    'MENTOR_PRACTICE.md',
    'PROJECT_CONTRACT.md',
]

REQUIRED_DNA_KEYS = [
    'BUSINESS_DOMAIN_SUMMARY',
    'TECH_STACK_SUMMARY',
    'ACTORS_AND_ROLES_DESCRIPTION',
    'SYSTEM_ARCHITECTURE_APPROACH',
    'FRONTEND_BACKEND_SEPARATION_STRATEGY',
    'SECURITY_AND_AUTHENTICATION_STRATEGY',
    'BUSINESS_GAPS_AND_RESOLUTIONS',
    'INFRASTRUCTURE_AND_3RD_PARTY_INTEGRATIONS',
    'TDD_STRICTNESS_DECISION',
    'CODE_AUDIT_STRICTNESS_DECISION',
    'GIT_BRANCHING_STRATEGY_DECISION',
    'PULL_REQUEST_APPROVAL_POLICY',
]

CORE_CONSTITUTION_FILES = [
    '00-router.md',
    'ARCHITECTURE.md',
    'MASTER_RULES.md',
    'PERSONA_MENTOR.md',
    'META_RULES.md',
    'GIT_WORKFLOW.md'
]

STRUCTURAL_DIRECTIVES = [
    'MCP_POLICY_SECTION',
    'DYNAMIC_AUDIT_PATTERNS',
    'DYNAMIC_GRILL_QUESTIONS',
    'EXECUTION_HIERARCHY',
    'ENTERPRISE_CODE_STANDARDS',
    'ACADEMIC_CODE_STANDARDS',
    'DESIGN_SYSTEM_FOUNDATION',
    'PLAN_PROACTIVE_TRIGGERS',
    'EXECUTE_PROACTIVE_TRIGGERS',
    'AUDIT_PROACTIVE_TRIGGERS',
    'AUDIT_EVALUATION_POINTS',
    'MANDATORY_TEST_SCOPE',
]

NEGATION_PREFIX_RE = re.compile(
    r"\b(?:dilarang|tanpa|hindari|bebas|jangan|tidak\s+(?:perlu|memakai|menggunakan|wajib|ada)|bukan|lewati|no|avoid|forbid|without)\b",
    re.IGNORECASE,
)

ACADEMIC_MANIFEST_LEAK_PATTERNS = [
    ("FOR UPDATE / row locking", re.compile(r"\b(?:SELECT\s+[^\n;]{0,40}\s+FOR\s+UPDATE|FOR\s+UPDATE|lockForUpdate)\b", re.IGNORECASE)),
    ("flock() / Cache::lock", re.compile(r"\b(?:flock\s*\(|Cache::lock|Redis::lock)\b", re.IGNORECASE)),
    ("RateLimitFilter / rate limiter infra", re.compile(r"\b(?:RateLimitFilter|RateLimiter|ratelimit:)\b", re.IGNORECASE)),
    ("OpenAPI scorecard / api_scorecard.py", re.compile(r"\b(?:api_scorecard(?:\.py)?|OpenAPI\s+scorecard)\b", re.IGNORECASE)),
    ("5 Dimensi / Enterprise Code Standards", re.compile(r"\b(?:5\s+Dimensi\s+Enterprise|5\s+Enterprise\s+Matrix|Enterprise\s+Code\s+Standards)\b", re.IGNORECASE)),
    ("Clean Architecture / Repository Pattern", re.compile(r"\b(?:Clean\s+Architecture|Hexagonal\s+Architecture|Repository\s+Pattern|CQRS|Event\s+Sourcing)\b", re.IGNORECASE)),
]


def find_academic_manifest_leaks(text):
    """Deteksi kebocoran pola production berat pada manifest academic, mengabaikan klausa larangan/negasi."""
    hits = []
    seen = set()
    for line in str(text).splitlines():
        for label, pattern in ACADEMIC_MANIFEST_LEAK_PATTERNS:
            if label in seen:
                continue
            for m in pattern.finditer(line):
                prefix = line[:m.start()]
                last_clause = re.split(r"(?:(?<!\.)\.(?!\.)\s+|;\s+)", prefix)[-1]
                if NEGATION_PREFIX_RE.search(last_clause):
                    continue
                seen.add(label)
                hits.append(label)
                break
    return hits


def find_manifest(target_path=None):
    if target_path and os.path.isfile(target_path):
        return os.path.abspath(target_path)
    
    # Lokasi standar
    candidates = [
        os.path.join(os.getcwd(), '.agents', 'forge_manifest.json'),
        os.path.join(os.getcwd(), 'forge_manifest.json')
    ]
    for c in candidates:
        if os.path.isfile(c):
            return c
    return None


def validate_manifest(manifest_path, strict_markdown=False):
    issues = []
    warnings = []

    if not manifest_path or not os.path.isfile(manifest_path):
        return {
            "valid": False,
            "error": "Berkas manifest tidak ditemukan. Jalankan /forge-constitution untuk inisialisasi DNA proyek.",
            "issues": ["MANIFEST_NOT_FOUND"],
            "warnings": []
        }

    # 1. Parse JSON
    try:
        with open(manifest_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return {
            "valid": False,
            "error": f"Sintaks JSON korup: {e}",
            "issues": [f"JSON_SYNTAX_ERROR: {e}"],
            "warnings": []
        }
    except Exception as e:
        return {
            "valid": False,
            "error": f"Gagal membaca file: {e}",
            "issues": [f"IO_ERROR: {e}"],
            "warnings": []
        }

    # 2. Periksa Root Keys & rigor_tier
    rigor_tier = data.get('rigor_tier')
    resolved_tier = None
    if rigor_tier is None or not str(rigor_tier).strip():
        warnings.append("MISSING_RIGOR_TIER: Field 'rigor_tier' ('practice' | 'academic' | 'production') belum ditetapkan (manifest proyek legacy <= v3.5.0). Pilih tier saat /forge-update.")
    else:
        rt = str(rigor_tier).strip().lower()
        if rt not in VALID_TIERS:
            issues.append(f"INVALID_RIGOR_TIER: '{rigor_tier}' tidak valid (wajib 'practice', 'academic', atau 'production').")
        else:
            resolved_tier = rt

    root_keys_to_check = PRACTICE_REQUIRED_ROOT_KEYS if resolved_tier == 'practice' else REQUIRED_ROOT_KEYS
    for key in root_keys_to_check:
        if key not in data:
            issues.append(f"Missing root key: '{key}'")

    # 3. Periksa DNA Keys
    dna = data.get('dna', {})
    if not isinstance(dna, dict):
        issues.append("'dna' field harus berupa object/dictionary")
    else:
        dna_keys_to_check = REQUIRED_PRACTICE_DNA_KEYS if resolved_tier == 'practice' else REQUIRED_DNA_KEYS
        for k in dna_keys_to_check:
            val = dna.get(k, '')
            if not val or not str(val).strip():
                issues.append(f"Missing or empty DNA key: '{k}'")

    # 3a. Validasi khusus jobs[] pada manifest practice (opsional untuk proyek kelompok)
    if resolved_tier == 'practice' and 'jobs' in data and data['jobs'] is not None:
        jobs = data['jobs']
        if not isinstance(jobs, list):
            issues.append("'jobs' field pada manifest 'practice' harus berupa list/array")
        else:
            for idx, job in enumerate(jobs, start=1):
                if not isinstance(job, dict):
                    issues.append(f"Practice jobs[{idx}] harus berupa object/dictionary")
                    continue
                if not str(job.get('id') or '').strip():
                    issues.append(f"Practice jobs[{idx}] wajib memiliki key 'id' non-kosong")
                if not str(job.get('title') or '').strip():
                    issues.append(f"Practice jobs[{idx}] wajib memiliki key 'title' non-kosong")

    # 3b. Rich-Markdown Guard pada Directives (untuk academic/production; opsional di practice)
    directives = data.get('directives', {})
    if resolved_tier != 'practice':
        if not isinstance(directives, dict):
            issues.append("'directives' field harus berupa object/dictionary")
        else:
            for dk in STRUCTURAL_DIRECTIVES:
                if dk in directives and str(directives[dk]).strip():
                    dval = str(directives[dk])
                    if "\n" not in dval:
                        msg = f"FLAT_PARAGRAPH_DIRECTIVE: '{dk}' tidak mengandung newline ('\\n') — gunakan Rich Markdown (heading/bullet/tabel) agar hasil render_constitution.py rapi!"
                        if strict_markdown:
                            issues.append(msg)
                        else:
                            warnings.append(msg)

            # 3c. Penegakan Direktif Wajib Sesuai rigor_tier & Guard Kebocoran Production di Manifest Academic
            if resolved_tier == 'academic' and not str(directives.get('ACADEMIC_CODE_STANDARDS', '')).strip():
                issues.append("MISSING_TIER_DIRECTIVE: Proyek tier 'academic' wajib mengisi 'directives.ACADEMIC_CODE_STANDARDS'.")
            elif resolved_tier == 'production' and not str(directives.get('ENTERPRISE_CODE_STANDARDS', '')).strip():
                issues.append("MISSING_TIER_DIRECTIVE: Proyek tier 'production' wajib mengisi 'directives.ENTERPRISE_CODE_STANDARDS'.")

    if resolved_tier == 'academic':
        for section_name, section_obj in (('dna', dna), ('directives', directives)):
            if not isinstance(section_obj, dict):
                continue
            for sk, sval in section_obj.items():
                if not sval:
                    continue
                leaks = find_academic_manifest_leaks(sval)
                if leaks:
                    msg = (
                        f"PRODUCTION_LEAK_IN_ACADEMIC_MANIFEST: '{section_name}.{sk}' pada proyek tier 'academic' "
                        f"menyebut pola produksi berat {leaks} tanpa konteks larangan — sederhanakan atau nyatakan sebagai larangan eksplisit."
                    )
                    if strict_markdown:
                        issues.append(msg)
                    else:
                        warnings.append(msg)

    # 4. Verifikasi Berkas Fisik Konstitusi di Disk
    manifest_dir = os.path.dirname(manifest_path)
    agents_dir = manifest_dir if os.path.basename(manifest_dir) == '.agents' else os.path.join(os.path.dirname(manifest_path), '.agents')
    rules_dir = os.path.join(agents_dir, 'rules')

    existing_rules = []
    missing_rules = []
    expected_rule_files = PRACTICE_CORE_CONSTITUTION_FILES if resolved_tier == 'practice' else CORE_CONSTITUTION_FILES
    if os.path.isdir(rules_dir):
        for rule_file in expected_rule_files:
            full_path = os.path.join(rules_dir, rule_file)
            if os.path.isfile(full_path):
                existing_rules.append(rule_file)
            else:
                missing_rules.append(rule_file)
    else:
        warnings.append(f"Direktori konstitusi fisik belum terdeteksi di '{rules_dir}'.")

    if missing_rules:
        warnings.append(f"Berkas aturan konstitusi belum lengkap di disk: {', '.join(missing_rules)}")

    is_valid = len(issues) == 0

    return {
        "valid": is_valid,
        "manifest_path": manifest_path,
        "forge_version": data.get('forge_version', 'Unknown'),
        "project_name": data.get('project_name', 'Unnamed'),
        "rigor_tier": data.get('rigor_tier', 'legacy-unset'),
        "dna_count": len(dna) if isinstance(dna, dict) else 0,
        "directives_count": len(data.get('directives', {})) if isinstance(data.get('directives', dict), dict) else 0,
        "issues": issues,
        "warnings": warnings,
        "existing_rules": existing_rules,
        "missing_rules": missing_rules
    }


def main():
    target_path = None
    as_json = '--json' in sys.argv
    strict_markdown = '--strict-markdown' in sys.argv

    for arg in sys.argv[1:]:
        if not arg.startswith('--'):
            target_path = arg
            break

    manifest_file = find_manifest(target_path)
    result = validate_manifest(manifest_file, strict_markdown=strict_markdown)

    if as_json:
        print(json.dumps(result, indent=2))
        sys.exit(0 if result['valid'] else 1)

    # Output Bottom Line First!
    if result['valid']:
        print(f"**Vonis Integritas DNA: ✅ VALID (Grade A - Siap Operasional)**")
        print(f"Proyek: **{result['project_name']}** (FORGE v{result['forge_version']} | Tier: `{result['rigor_tier']}`)\n")
        print(f"- Path Manifest: `{result['manifest_path']}`")
        print(f"- Total Entri DNA: {result['dna_count']} variabel")
        print(f"- Total Directives: {result['directives_count']} direktif")
        if result['existing_rules']:
            print(f"- Berkas Konstitusi Terverifikasi: {', '.join(result['existing_rules'])}")
        if result['warnings']:
            print("\n⚠️ **Catatan Peringatan:**")
            for w in result['warnings']:
                print(f"  - {w}")
        sys.exit(0)
    else:
        print(f"**Vonis Integritas DNA: ❌ INVALID / INTEGRITAS CACAT**\n")
        if 'error' in result:
            print(f"Error: {result['error']}\n")
        if result['issues']:
            print("🚨 **Daftar Isu yang Wajib Diperbaiki:**")
            for iss in result['issues']:
                print(f"  - {iss}")
        sys.exit(1)


if __name__ == '__main__':
    main()
