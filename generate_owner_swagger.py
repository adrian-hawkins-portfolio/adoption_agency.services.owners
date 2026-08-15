#!/usr/bin/env python3
"""
Fetches an OpenAPI spec from a running local server, generates an Angular
TypeScript client using openapi-generator-cli (via npx.cmd), and builds
the resulting npm package.

Requires:
    - Node.js / npm installed (npx.cmd available on PATH)
    - Java installed (openapi-generator-cli requires a JRE)
    - `requests` python package (pip install requests)
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

import requests

# --------------------------------------------------------------------------
# Configuration - edit these as needed
# --------------------------------------------------------------------------
OPENAPI_URL = "http://localhost:8084/openapi.json"
OUTPUT_DIR = Path("build")
SPEC_FILE = Path("openapi.json")

PACKAGE_NAME = "@adoption-agency/owners-service"   # <-- set your package name here
PACKAGE_VERSION = "1.0.0"        # <-- set your package version here

PACKED_OUTPUT_DIR = Path("build") / "output"  # where the final .tgz gets copied to


def fetch_openapi_spec(url: str, dest: Path) -> None:
    print(f"Fetching OpenAPI spec from {url} ...")
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()

    try:
        spec = resp.json()
    except json.JSONDecodeError as e:
        print("ERROR: Response was not valid JSON.", file=sys.stderr)
        raise SystemExit(1) from e

    dest.write_text(json.dumps(spec, indent=2), encoding="utf-8")
    print(f"Saved spec to {dest.resolve()}")


def run_generator(spec_file: Path, output_dir: Path, package_name: str, package_version: str) -> None:
    print("Running openapi-generator-cli (typescript-angular)...")

    additional_props = f"npmName={package_name},npmVersion={package_version}"

    cmd = [
        "npx.cmd",
        "@openapitools/openapi-generator-cli",
        "generate",
        "-i", str(spec_file),
        "-g", "typescript-angular",
        "-o", str(output_dir),
        "--additional-properties", additional_props,
    ]

    result = subprocess.run(cmd, shell=False)
    if result.returncode != 0:
        print("ERROR: openapi-generator-cli failed.", file=sys.stderr)
        raise SystemExit(result.returncode)

    print(f"Client generated in {output_dir.resolve()}")


def npm_install_and_build(output_dir: Path) -> None:
    package_json = output_dir / "package.json"
    if not package_json.exists():
        print(f"ERROR: No package.json found in {output_dir}", file=sys.stderr)
        raise SystemExit(1)

    print("Running npm install...")
    install = subprocess.run(["npm.cmd", "install"], cwd=output_dir, shell=False)
    if install.returncode != 0:
        print("ERROR: npm install failed.", file=sys.stderr)
        raise SystemExit(install.returncode)

    print("Running npm run build...")
    build = subprocess.run(["npm.cmd", "run", "build"], cwd=output_dir, shell=False)
    if build.returncode != 0:
        print("ERROR: npm run build failed.", file=sys.stderr)
        raise SystemExit(build.returncode)

    print("Build completed successfully.")


def find_packable_dir(output_dir: Path) -> Path:
    """
    ng-packagr based generators usually emit the final, packable package.json
    into a 'dist' subfolder after build. Some generator versions instead
    build in place. Check dist/ first, then fall back to the top-level dir.
    """
    dist_dir = output_dir / "dist"
    if (dist_dir / "package.json").exists():
        return dist_dir

    if (output_dir / "package.json").exists():
        return output_dir

    print(f"ERROR: Could not find a built package.json in {dist_dir} or {output_dir}", file=sys.stderr)
    raise SystemExit(1)


def npm_pack(pack_dir: Path, dest_dir: Path) -> Path:
    print(f"Running npm pack in {pack_dir} ...")
    result = subprocess.run(
        ["npm.cmd", "pack", "--json"],
        cwd=pack_dir,
        shell=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print("ERROR: npm pack failed.", file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        raise SystemExit(result.returncode)

    try:
        pack_info = json.loads(result.stdout)
        tgz_filename = pack_info[0]["filename"]
    except (json.JSONDecodeError, KeyError, IndexError):
        # Fallback: find the newest .tgz in pack_dir if --json output is unavailable
        tgz_candidates = sorted(pack_dir.glob("*.tgz"), key=lambda p: p.stat().st_mtime, reverse=True)
        if not tgz_candidates:
            print("ERROR: Could not determine generated .tgz filename.", file=sys.stderr)
            raise SystemExit(1)
        tgz_filename = tgz_candidates[0].name

    src_tgz = pack_dir / tgz_filename

    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_tgz = dest_dir / tgz_filename
    shutil.copy2(src_tgz, dest_tgz)

    print(f"Packed tarball: {dest_tgz.resolve()}")
    return dest_tgz


def main():
    fetch_openapi_spec(OPENAPI_URL, SPEC_FILE)
    run_generator(SPEC_FILE, OUTPUT_DIR, PACKAGE_NAME, PACKAGE_VERSION)
    npm_install_and_build(OUTPUT_DIR)

    pack_dir = find_packable_dir(OUTPUT_DIR)
    tgz_path = npm_pack(pack_dir, PACKED_OUTPUT_DIR)

    print()
    print("Done. Install this package elsewhere with:")
    print(f"    npm install {tgz_path.resolve()} --legacy-peer-deps")


if __name__ == "__main__":
    main()