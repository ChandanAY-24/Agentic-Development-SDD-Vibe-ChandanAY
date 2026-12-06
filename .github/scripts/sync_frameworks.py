#!/usr/bin/env python3
"""Sync shared scripts and dashboard files from sdlc-framework to vibe-code-framework and adlc-framework.

Reuses the canonical file lists and ignore rules from check_framework_parity.py.

Usage:
    python .github/scripts/sync_frameworks.py --check
    python .github/scripts/sync_frameworks.py --dry-run
    python .github/scripts/sync_frameworks.py
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_framework_parity as parity  # noqa: E402


def sync_frameworks(dry_run: bool = False) -> tuple[int, int]:
    """Propagate shared scripts and dashboard files from sdlc-framework to sibling frameworks.

    Returns (copied_count, removed_count).
    """
    ref_name = "sdlc-framework"
    ref_root = parity.FRAMEWORKS[ref_name]
    ref_dash_files = parity.collect_dashboard_files(ref_root)

    copied = 0
    removed = 0

    for target_name, target_root in parity.FRAMEWORKS.items():
        if target_name == ref_name:
            continue

        # 1. Sync shared scripts
        for script in parity.SHARED_SCRIPTS:
            src = ref_root / "scripts" / script
            dst = target_root / "scripts" / script
            if not src.exists():
                raise FileNotFoundError(f"Missing reference script: {src}")
            if dst.exists() and parity.sha256(src) == parity.sha256(dst):
                continue
            rel = dst.relative_to(parity.ROOT).as_posix()
            if dry_run:
                print(f"[dry-run] copy {src.relative_to(parity.ROOT).as_posix()} -> {rel}")
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                print(f"synced: {rel}")
            copied += 1

        # 2. Sync shared project-dashboard files
        target_dash_files = parity.collect_dashboard_files(target_root)

        for rel_posix, src in sorted(ref_dash_files.items()):
            dst = target_root / "project-dashboard" / rel_posix
            if dst.exists() and parity.sha256(src) == parity.sha256(dst):
                continue
            rel = dst.relative_to(parity.ROOT).as_posix()
            if dry_run:
                print(f"[dry-run] copy {src.relative_to(parity.ROOT).as_posix()} -> {rel}")
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
                print(f"synced: {rel}")
            copied += 1

        # 3. Remove stale shared dashboard files that no longer exist in sdlc-framework
        for rel_posix, dst in sorted(target_dash_files.items()):
            if rel_posix in ref_dash_files:
                continue
            rel = dst.relative_to(parity.ROOT).as_posix()
            if dry_run:
                print(f"[dry-run] remove stale {rel}")
            else:
                dst.unlink()
                print(f"removed stale: {rel}")
            removed += 1

    return copied, removed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync shared scripts and dashboard files across all 3 frameworks."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify parity without modifying files (delegates to check_framework_parity.py).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show files that would be copied or removed without modifying disk.",
    )
    args = parser.parse_args()

    if args.check:
        return parity.main()

    copied, removed = sync_frameworks(dry_run=args.dry_run)
    prefix = "[dry-run] " if args.dry_run else ""
    print(f"{prefix}sync_frameworks: {copied} file(s) synced, {removed} stale file(s) removed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
