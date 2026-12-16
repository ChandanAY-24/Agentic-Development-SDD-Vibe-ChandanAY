#!/usr/bin/env python3
"""Unit tests for .github/scripts/package_frameworks.py."""

from __future__ import annotations

import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import package_frameworks  # noqa: E402


class PackageFrameworksTests(unittest.TestCase):
    def test_check_mode_passes_for_all_targets(self) -> None:
        exit_code = package_frameworks.main(["--check"])
        self.assertEqual(exit_code, 0)

    def test_builds_clean_separable_archives_and_checksums(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            out_dir = Path(tmp_dir)
            exit_code = package_frameworks.main(["--output", str(out_dir)])
            self.assertEqual(exit_code, 0)

            sums_path = out_dir / "SHA256SUMS.txt"
            self.assertTrue(sums_path.is_file())
            sums_lines = [line.strip() for line in sums_path.read_text(encoding="utf-8").splitlines() if line.strip()]
            self.assertEqual(len(sums_lines), len(package_frameworks.TARGETS) * 2)

            recorded_sums: dict[str, str] = {}
            for line in sums_lines:
                digest, filename = line.split("  ", maxsplit=1)
                recorded_sums[filename] = digest

            for target in package_frameworks.TARGETS:
                zip_path = out_dir / f"{target}.zip"
                tar_path = out_dir / f"{target}.tar.gz"
                self.assertTrue(zip_path.is_file(), f"Missing {zip_path.name}")
                self.assertTrue(tar_path.is_file(), f"Missing {tar_path.name}")
                self.assertEqual(package_frameworks.sha256_file(zip_path), recorded_sums[zip_path.name])
                self.assertEqual(package_frameworks.sha256_file(tar_path), recorded_sums[tar_path.name])

                with zipfile.ZipFile(zip_path, "r") as zf:
                    names = zf.namelist()
                self.assertIn(f"{target}/README.md", names)
                self.assertIn(f"{target}/LICENSE.md", names)
                self.assertFalse(any("node_modules/" in n for n in names))
                self.assertFalse(any("/.git/" in n or n.startswith(".git/") for n in names))

                with tarfile.open(tar_path, "r:gz") as tf:
                    tar_names = tf.getnames()
                self.assertIn(f"{target}/README.md", tar_names)
                self.assertIn(f"{target}/LICENSE.md", tar_names)
                self.assertFalse(any("node_modules/" in n for n in tar_names))


if __name__ == "__main__":
    unittest.main()
