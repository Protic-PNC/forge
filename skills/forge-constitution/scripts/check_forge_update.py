#!/usr/bin/env python3
"""
check_forge_update.py
Ringan, Fail-Open, & Pure-Stdlib Update Sync / Checker untuk FORGE (0 pip install).

Dua mode operasi:
1. --mode plugin-sync --forge-root "<FORGE_ROOT>"
   Dipakai di awal /forge-constitution & /forge-update:
   - Jika <FORGE_ROOT> adalah repositori Git yang bersih, jalankan `git pull --ff-only origin main` (timeout 5s).
   - Jika non-Git (mis. hasil `agy plugin install <url>`), bandingkan plugin.json lokal vs GitHub remote (timeout 3s)
     dan tampilkan instruksi pembaruan 1 baris bila tertinggal.
   - 100% fail-open saat offline/firewall/working tree kotor (tidak pernah memblokir alur kerja).

2. --mode project-check --target-root "."
   Dipakai secara read-only di Fase 0 /feature-spec pada proyek target:
   - Menggunakan cache cooldown 24 jam di direktori temp OS (0 berkas ditulis ke repo proyek).
   - Membandingkan `forge_version` di `.agents/forge_manifest.json` vs `plugin.json` terbaru di GitHub (timeout 2.5s).
   - Jika tertinggal, mencetak tepat 1 baris info ringan agar user tahu `/forge-update` tersedia.
   - Jika sudah terbaru atau offline, diam (output kosong) dan selalu keluar dengan Exit Code 0.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_REMOTE_PLUGIN_URL = "https://raw.githubusercontent.com/Protic-PNC/forge/main/plugin.json"
DEFAULT_REPO_URL = "https://github.com/Protic-PNC/forge"


def parse_semver(ver):
    if not ver:
        return (0, 0, 0)
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", str(ver))
    if not m:
        return (0, 0, 0)
    return tuple(int(x) for x in m.groups())


def read_json_safe(path):
    if not path or not os.path.isfile(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def fetch_remote_version(url, timeout=2.5):
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "FORGE-Update-Checker/1.0", "Accept": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if getattr(resp, "status", 200) != 200:
                return None, f"HTTP_{getattr(resp, 'status', 'ERR')}"
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
            ver = str(data.get("version") or "").strip()
            return (ver or None), None
    except Exception as exc:
        return None, type(exc).__name__


def run_plugin_sync(forge_root, remote_url, timeout=5.0):
    forge_root = os.path.abspath(forge_root)
    plugin_json_path = os.path.join(forge_root, "plugin.json")
    local_data = read_json_safe(plugin_json_path) or {}
    version_before = str(local_data.get("version") or "").strip() or None

    git_dir = os.path.join(forge_root, ".git")
    result = {
        "ok": True,
        "mode": "plugin-sync",
        "forge_root": forge_root,
        "install_type": "git" if os.path.exists(git_dir) else "static",
        "version_before": version_before,
        "version_after": version_before,
        "remote_version": None,
        "status": "UP_TO_DATE",
        "message": "",
    }

    if os.path.exists(git_dir):
        try:
            st = subprocess.run(
                ["git", "-C", forge_root, "status", "--porcelain"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=3.0,
            )
            if st.returncode == 0 and st.stdout.strip():
                result["status"] = "SKIPPED_DIRTY_TREE"
                result["message"] = "Plugin FORGE memiliki perubahan lokal belum di-commit; auto-pull dilewati agar aman."
                return result

            pull = subprocess.run(
                ["git", "-C", forge_root, "pull", "--ff-only", "origin", "main"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=timeout,
            )
            after_data = read_json_safe(plugin_json_path) or {}
            version_after = str(after_data.get("version") or "").strip() or version_before
            result["version_after"] = version_after

            if pull.returncode != 0:
                result["status"] = "OFFLINE_OR_SKIPPED"
                result["message"] = "Pre-Flight git pull dilewati (offline atau cabang lokal berbeda); melanjutkan dengan versi lokal."
                return result

            if version_before and version_after and parse_semver(version_after) > parse_semver(version_before):
                result["status"] = "UPDATED_GIT_PULL"
                result["message"] = f"Plugin FORGE berhasil diperbarui otomatis: v{version_before} → v{version_after}."
            else:
                result["status"] = "UP_TO_DATE"
                result["message"] = f"Plugin FORGE lokal sudah mutakhir (v{version_after or 'unknown'})."
            return result
        except Exception:
            result["status"] = "OFFLINE_OR_SKIPPED"
            result["message"] = "Pre-Flight git pull dilewati (timeout/error); melanjutkan dengan versi lokal."
            return result

    # Instalasi non-Git (mis. agy plugin install <url> atau Marketplace)
    remote_ver, err = fetch_remote_version(remote_url, timeout=min(timeout, 3.0))
    result["remote_version"] = remote_ver
    if err or not remote_ver:
        result["status"] = "OFFLINE_SKIPPED"
        result["message"] = ""
        return result

    if version_before and parse_semver(remote_ver) > parse_semver(version_before):
        result["status"] = "UPDATE_AVAILABLE_MANUAL"
        result["message"] = (
            f"ℹ️ Versi FORGE lebih baru tersedia di GitHub: v{version_before} → v{remote_ver}. "
            f"Jalankan `agy plugin install {DEFAULT_REPO_URL}` untuk memperbarui instalasi plugin."
        )
    else:
        result["status"] = "UP_TO_DATE"
        result["message"] = f"Plugin FORGE sudah mutakhir (v{version_before or remote_ver})."
    return result


def get_cache_path(target_root):
    key = hashlib.sha256(os.path.abspath(target_root).lower().encode("utf-8")).hexdigest()[:12]
    return os.path.join(tempfile.gettempdir(), f"forge_update_check_{key}.json")


def run_project_check(target_root, remote_url, ttl_hours=24.0, timeout=2.5):
    target_root = os.path.abspath(target_root)
    manifest_path = os.path.join(target_root, ".agents", "forge_manifest.json")
    manifest = read_json_safe(manifest_path)

    result = {
        "ok": True,
        "mode": "project-check",
        "target_root": target_root,
        "local_version": None,
        "remote_version": None,
        "cached": False,
        "status": "NO_MANIFEST",
        "message": "",
    }

    if not manifest:
        return result

    local_ver = str(manifest.get("forge_version") or "").strip() or None
    result["local_version"] = local_ver
    if not local_ver:
        return result

    cache_path = get_cache_path(target_root)
    now = time.time()
    remote_ver = None

    if ttl_hours > 0:
        cached = read_json_safe(cache_path)
        if cached and isinstance(cached.get("checked_at"), (int, float)):
            if (now - float(cached["checked_at"])) < (ttl_hours * 3600.0) and cached.get("remote_version"):
                remote_ver = str(cached["remote_version"])
                result["cached"] = True

    if remote_ver is None:
        fetched_ver, err = fetch_remote_version(remote_url, timeout=timeout)
        if err or not fetched_ver:
            result["status"] = "OFFLINE_SKIPPED"
            return result
        remote_ver = fetched_ver
        try:
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump({"checked_at": now, "remote_version": remote_ver}, f)
        except Exception:
            pass

    result["remote_version"] = remote_ver
    if parse_semver(remote_ver) > parse_semver(local_ver):
        result["status"] = "UPDATE_AVAILABLE"
        result["message"] = (
            f"ℹ️ Pembaruan FORGE tersedia: v{local_ver} → v{remote_ver}. "
            "Jalankan `/forge-update` kapan pun kamu siap menyelaraskan konstitusi proyek ini."
        )
    else:
        result["status"] = "UP_TO_DATE"
    return result


def main():
    parser = argparse.ArgumentParser(description="FORGE Lightweight Fail-Open Update Sync & Checker (Pure Stdlib).")
    parser.add_argument("--mode", choices=["plugin-sync", "project-check"], required=True)
    parser.add_argument(
        "--forge-root",
        default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")),
        help="Path ke root direktori plugin FORGE (untuk --mode plugin-sync)",
    )
    parser.add_argument("--target-root", default=".", help="Path ke root proyek target (untuk --mode project-check)")
    parser.add_argument("--remote-url", default=DEFAULT_REMOTE_PLUGIN_URL, help="URL raw plugin.json remote (opsional)")
    parser.add_argument("--ttl-hours", type=float, default=24.0, help="Cooldown cache jam untuk project-check (default: 24)")
    parser.add_argument("--timeout", type=float, default=3.0, help="Timeout jaringan/git dalam detik")
    parser.add_argument("--json", action="store_true", help="Output JSON terstruktur")
    args = parser.parse_args()

    if args.mode == "plugin-sync":
        report = run_plugin_sync(args.forge_root, args.remote_url, timeout=max(args.timeout, 4.0))
    else:
        report = run_project_check(args.target_root, args.remote_url, ttl_hours=args.ttl_hours, timeout=args.timeout)

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    elif report.get("message"):
        print(report["message"])

    # Selalu fail-open Exit 0 agar tidak pernah memblokir sesi developer
    sys.exit(0)


if __name__ == "__main__":
    main()
