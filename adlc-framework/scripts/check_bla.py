#!/usr/bin/env python3
"""Zero-dependency BLA (Boundary, Legal/License, Attribution & Anti-Bypass) checker.

Usage:
    python scripts/check_bla.py
    python scripts/check_bla.py --path . --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "dist", "build", "__pycache__", ".venv", "venv", "fixtures"}
SKIP_FILES = {"check_bla.py", "pre_tool_guard.py", "ai_security_check.py", "test_framework_scripts.js"}
SCAN_EXTS = {".py", ".js", ".ts", ".tsx", ".jsx", ".sh", ".ps1", ".md", ".yaml", ".yml", ".json", ".log"}

REQUIRED_PROVENANCE_FIELDS = [
    "source",
    "access method",
    "license",
    "clean-room boundary",
    "approver",
]

BYPASS_RULES: list[tuple[str, str, re.Pattern[str], str]] = [
    (
        "BLA-001",
        "CRITICAL",
        re.compile(r"--disable-web-security\b"),
        "Browser security/CORS bypass flag (--disable-web-security) is prohibited.",
    ),
    (
        "BLA-002",
        "CRITICAL",
        re.compile(r"\b(?:2captcha|anti-captcha|capsolver)\b", re.IGNORECASE),
        "CAPTCHA-solving service reference is prohibited under BLA anti-bot boundaries.",
    ),
    (
        "BLA-003",
        "HIGH",
        re.compile(r"""(?:Cookie|Authorization)\s*:\s*(?:Bearer\s+)?[A-Za-z0-9._-]{24,}"""),
        "Possible unredacted session cookie or Bearer token literal detected.",
    ),
    (
        "BLA-004",
        "CRITICAL",
        re.compile(r"""NODE_TLS_REJECT_UNAUTHORIZED\s*=\s*['"]?0\b"""),
        "TLS certificate verification bypass (NODE_TLS_REJECT_UNAUTHORIZED=0) is prohibited.",
    ),
]


def check_provenance_file(root: Path) -> list[dict[str, Any]]:
    """Validate docs/provenance.md structure and approval readiness if present."""
    prov = root / "docs" / "provenance.md"
    if not prov.is_file():
        return []

    findings: list[dict[str, Any]] = []
    text = prov.read_text(encoding="utf-8", errors="replace")
    lower = text.lower()
    missing = [field for field in REQUIRED_PROVENANCE_FIELDS if field not in lower]
    if missing:
        findings.append({
            "rule": "BLA-PROV-001",
            "severity": "HIGH",
            "file": "docs/provenance.md",
            "line": 1,
            "message": f"Missing required provenance fields: {', '.join(missing)}.",
        })

    for lineno, line in enumerate(text.splitlines(), start=1):
        if re.search(r"\[(PENDING|UNVERIFIED)\]", line, re.IGNORECASE):
            findings.append({
                "rule": "BLA-PROV-002",
                "severity": "MEDIUM",
                "file": "docs/provenance.md",
                "line": lineno,
                "message": "Unresolved [PENDING] or [UNVERIFIED] provenance entry must be resolved before spec approval.",
            })
    return findings


def scan_path(target: Path) -> list[dict[str, Any]]:
    """Scan target directory/file for BLA bypasses and provenance issues."""
    findings = check_provenance_file(target) if target.is_dir() else []
    files = (
        [target]
        if target.is_file()
        else [
            p
            for p in sorted(target.rglob("*"))
            if p.is_file()
            and not (set(p.parts) & SKIP_DIRS)
            and p.name not in SKIP_FILES
            and p.suffix.lower() in SCAN_EXTS
        ]
    )

    base = target if target.is_dir() else target.parent
    for file_path in files:
        try:
            text = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rel = file_path.relative_to(base).as_posix()
        for lineno, line in enumerate(text.splitlines(), start=1):
            for rule_id, severity, pattern, message in BYPASS_RULES:
                if pattern.search(line):
                    findings.append({
                        "rule": rule_id,
                        "severity": severity,
                        "file": rel,
                        "line": lineno,
                        "message": message,
                    })
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="BLA Clean-Room & Anti-Bypass Check")
    parser.add_argument("--path", default=str(DEFAULT_ROOT), help="Directory or file to scan")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    target = Path(args.path).resolve()
    findings = scan_path(target)
    if args.json:
        print(json.dumps({"target": str(target), "findings": findings, "count": len(findings)}, indent=2))
    else:
        if findings:
            print(f"check_bla: FAILED ({len(findings)} finding(s))")
            for item in findings:
                print(f"  - [{item['severity']}] {item['rule']} {item['file']}:{item['line']} - {item['message']}")
        else:
            print(f"check_bla: OK (0 findings in {target.name})")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
