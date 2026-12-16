#!/usr/bin/env python3
"""Package each standalone framework/guide into separable .zip and .tar.gz release archives."""

from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGETS = (
    "vibe-code-framework",
    "sdlc-framework",
    "adlc-framework",
    "ca-skills-guide",
)


def list_tracked_files(target: str) -> list[Path]:
    """Return sorted relative Paths of git-tracked files under `target` that exist on disk."""
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", target],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    raw_entries = [entry for entry in result.stdout.decode("utf-8").split("\0") if entry]
    files = [ROOT / entry for entry in sorted(raw_entries) if (ROOT / entry).is_file()]
    return files


def build_zip(target: str, files: list[Path], out_path: Path, license_file: Path | None) -> None:
    """Write a deterministic-structure ZIP archive for `target`."""
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for file_path in files:
            arcname = file_path.relative_to(ROOT).as_posix()
            zf.write(file_path, arcname=arcname)
        if license_file is not None and license_file.is_file():
            license_arcname = f"{target}/LICENSE.md"
            if license_arcname not in zf.namelist():
                zf.write(license_file, arcname=license_arcname)


def build_tar_gz(target: str, files: list[Path], out_path: Path, license_file: Path | None) -> None:
    """Write a gzip-compressed tar archive for `target`."""
    with tarfile.open(out_path, "w:gz") as tf:
        seen: set[str] = set()
        for file_path in files:
            arcname = file_path.relative_to(ROOT).as_posix()
            tf.add(file_path, arcname=arcname, recursive=False)
            seen.add(arcname)
        if license_file is not None and license_file.is_file():
            license_arcname = f"{target}/LICENSE.md"
            if license_arcname not in seen:
                tf.add(license_file, arcname=license_arcname, recursive=False)


def sha256_file(path: Path) -> str:
    """Compute SHA-256 hex digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Package separable Agentic-SDD-Vibe framework archives for GitHub Releases."
    )
    parser.add_argument(
        "--targets",
        nargs="+",
        choices=TARGETS,
        default=list(TARGETS),
        help="Target directories to package (default: all 4).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / "releases",
        help="Output directory for generated archives (default: dist/releases).",
    )
    parser.add_argument(
        "--no-license",
        action="store_true",
        help="Do not embed root LICENSE.md inside each standalone archive.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify git-tracked files exist for all selected targets without writing archives.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    license_file = None if args.no_license else (ROOT / "LICENSE.md")

    target_files: dict[str, list[Path]] = {}
    for target in args.targets:
        files = list_tracked_files(target)
        if not files:
            print(f"[ERROR] No git-tracked files found for '{target}'.", file=sys.stderr)
            return 1
        target_files[target] = files
        print(f"[OK] {target}: {len(files)} git-tracked files ready")

    if args.check:
        return 0

    out_dir = args.output if args.output.is_absolute() else (ROOT / args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    checksum_lines: list[str] = []
    for target, files in target_files.items():
        zip_path = out_dir / f"{target}.zip"
        tar_path = out_dir / f"{target}.tar.gz"
        build_zip(target, files, zip_path, license_file)
        build_tar_gz(target, files, tar_path, license_file)
        for archive in (zip_path, tar_path):
            checksum_lines.append(f"{sha256_file(archive)}  {archive.name}")
        print(f"[PACKAGED] {target} -> {zip_path.name}, {tar_path.name}")

    sums_path = out_dir / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
    print(f"[CHECKSUMS] Wrote {sums_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
