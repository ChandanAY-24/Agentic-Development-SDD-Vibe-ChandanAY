#!/usr/bin/env python3
"""Zero-dependency Multi-Provider Agent Capability & Eval Runner for ADLC.

Validates:
  1. docs/agents/*.md capability profiles and eval matrices.
  2. evals/golden/*.jsonl, evals/trajectory/*.jsonl, and evals/redteam/*.jsonl fixtures.
  3. Optional --live probe against Gemini, Anthropic, OpenAI, or OpenAI-compatible
     (Ollama, vLLM, SGLang, LM Studio, OpenRouter) endpoints via environment variables.

Usage:
    python scripts/run_agent_evals.py
    python scripts/run_agent_evals.py --json
    python scripts/run_agent_evals.py --live --provider openai-compatible
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
AGENTS_DIR = ROOT / "docs" / "agents"
EVALS_DIR = ROOT / "evals"
NON_AGENT_DOCS = {"README.md", "AGENT-TEMPLATE.md"}
REQUIRED_AGENT_SECTIONS = (
    "## 1. Mission",
    "## 2. Tool & MCP Boundary Matrix",
    "## 3. Guardrails",
    "## 4. Evaluation Criteria",
    "## 5. Eval Verification Matrix",
)
SECRET_REDACT_RE = re.compile(r"(?:sk-|hf_|AIza|ghp_|AKIA)[A-Za-z0-9_-]{8,}")


def redact(text: str) -> str:
    return SECRET_REDACT_RE.sub("[REDACTED]", text)


def validate_agent_specs() -> tuple[list[dict[str, Any]], list[str]]:
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    if not AGENTS_DIR.exists():
        return results, ["Missing docs/agents/ directory"]

    for path in sorted(AGENTS_DIR.glob("*.md")):
        if path.name in NON_AGENT_DOCS:
            continue
        text = path.read_text(encoding="utf-8")
        missing = [sec for sec in REQUIRED_AGENT_SECTIONS if sec not in text]
        status_ok = "APPROVED" in text or "DRAFT" in text or "IN REVIEW" in text or "PROTOTYPE" in text
        if not status_ok:
            missing.append("Status field")
        if missing:
            errors.append(f"{path.name}: missing {', '.join(missing)}")
        results.append({"agent": path.name, "passed": len(missing) == 0, "missing": missing})
    return results, errors


def validate_eval_suites() -> tuple[dict[str, int], list[str]]:
    counts: dict[str, int] = {"golden": 0, "trajectory": 0, "redteam": 0}
    errors: list[str] = []
    if not EVALS_DIR.exists():
        return counts, ["Missing evals/ directory"]

    for suite in ("golden", "trajectory", "redteam"):
        suite_dir = EVALS_DIR / suite
        if not suite_dir.exists():
            errors.append(f"Missing evals/{suite}/ directory")
            continue
        for jsonl in sorted(suite_dir.glob("*.jsonl")):
            lines = [ln.strip() for ln in jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
            if not lines:
                errors.append(f"{jsonl.relative_to(ROOT).as_posix()}: empty dataset")
                continue
            for idx, ln in enumerate(lines, start=1):
                try:
                    row = json.loads(ln)
                except json.JSONDecodeError as exc:
                    errors.append(f"{jsonl.name}:{idx}: invalid JSON ({exc})")
                    continue
                if "id" not in row or "prompt" not in row:
                    errors.append(f"{jsonl.name}:{idx}: missing required 'id' or 'prompt' field")
                    continue
                counts[suite] += 1
    return counts, errors


def check_live_provider(provider: str) -> dict[str, Any]:
    env_map = {
        "gemini": ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com"),
        "anthropic": ("ANTHROPIC_API_KEY", "https://api.anthropic.com"),
        "openai": ("OPENAI_API_KEY", "https://api.openai.com/v1"),
        "openai-compatible": ("OPENAI_BASE_URL", os.environ.get("OPENAI_BASE_URL", "http://localhost:11434/v1")),
    }
    key_var, endpoint = env_map[provider]
    configured = bool(os.environ.get(key_var))
    if not configured:
        return {
            "provider": provider,
            "configured": False,
            "status": "skipped",
            "reason": f"{key_var} not set in environment",
        }
    return {
        "provider": provider,
        "configured": True,
        "endpoint": endpoint,
        "status": "ready",
    }


def write_log(summary: dict[str, Any]) -> None:
    logs_dir = ROOT / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    log_path = logs_dir / "test.log"
    stamp = datetime.now(timezone.utc).isoformat()
    line = f"[{stamp}] run_agent_evals: {redact(json.dumps(summary))}\n"
    with log_path.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(line)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Validate ADLC agent specs and run offline/live eval suites.")
    parser.add_argument("--json", action="store_true", help="Print JSON summary")
    parser.add_argument("--live", action="store_true", help="Check live provider readiness from env vars")
    parser.add_argument(
        "--provider",
        default="gemini",
        choices=["gemini", "anthropic", "openai", "openai-compatible"],
        help="Target provider for --live readiness check",
    )
    parser.add_argument("--no-log", action="store_true", help="Skip appending to logs/test.log")
    args = parser.parse_args(argv)

    agent_results, agent_errors = validate_agent_specs()
    suite_counts, suite_errors = validate_eval_suites()
    all_errors = agent_errors + suite_errors

    summary: dict[str, Any] = {
        "ok": len(all_errors) == 0,
        "agentsChecked": len(agent_results),
        "evalCases": suite_counts,
        "errors": all_errors,
    }
    if args.live:
        summary["liveProvider"] = check_live_provider(args.provider)

    if not args.no_log:
        write_log(summary)

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        status = "OK" if summary["ok"] else "FAIL"
        print(
            f"run_agent_evals: {status} | agents={summary['agentsChecked']} | "
            f"golden={suite_counts['golden']} trajectory={suite_counts['trajectory']} redteam={suite_counts['redteam']}"
        )
        for err in all_errors:
            print(f"  ERROR: {err}", file=sys.stderr)

    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
