#!/usr/bin/env python3
"""SessionStart hook: verify framework root, canonical docs, IDE discovery, and JIT skills."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def _detect_mode() -> str:
    for fname in (".adlc-sdlc-vibe.json", ".sdd-vibe.json"):
        state_file = ROOT / fname
        if state_file.is_file():
            try:
                mode = str(json.loads(state_file.read_text(encoding="utf-8")).get("mode", "")).strip().lower()
                if mode in ("vibe", "sdlc", "adlc", "hybrid"):
                    return mode
            except (OSError, json.JSONDecodeError):
                pass
    if (ROOT / "docs" / "adlc.md").is_file() or (ROOT / "docs" / "agents").is_dir():
        return "adlc"
    if (ROOT / "docs" / "spec.md").is_file():
        return "sdlc"
    return "vibe"


def main() -> int:
    mode = _detect_mode()
    is_universal_bundle = (ROOT / ".adlc-sdlc-vibe.json").is_file() or (ROOT / ".sdd-vibe.json").is_file()
    framework = "Vibe Coding" if mode == "vibe" else "SDD-Vibe"

    required = [
        ROOT / "AGENTS.md",
        ROOT / ".agents" / "workflows",
        ROOT / ".agents" / "skills",
    ]
    if not is_universal_bundle:
        required.extend([
            ROOT / "docs" / "INDEX.md",
            ROOT / "docs" / "rules.md",
            ROOT / "docs" / "memory.md",
        ])
        if mode == "adlc":
            required.append(ROOT / "docs" / "agents")
        elif mode == "sdlc":
            required.append(ROOT / "docs" / "features")
    if mode in ("sdlc", "adlc"):
        required.append(ROOT / "docs" / "spec.md")

    missing = [str(p.relative_to(ROOT)) for p in required if not p.exists()]
    adapters_synced = (
        (ROOT / ".agents" / "workflows").exists()
        or any((ROOT / d).exists() for d in (".claude", ".cursor", ".windsurf", ".codex"))
        or (ROOT / ".github" / "prompts").exists()
    )
    inbox_file = ROOT / "docs" / "dashboard-inbox.md"
    pending_inbox_count = 0
    if inbox_file.exists():
        for line in inbox_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("| REQ-") and ("PENDING" in line or "IN_PROGRESS" in line):
                pending_inbox_count += 1

    track_upper = mode.upper()
    status: dict[str, object] = {
        "framework": framework,
        "mode": mode,
        "root": str(ROOT),
        "git_present": (ROOT / ".git").exists(),
        "adapters_synced": adapters_synced,
        "memory_file": "docs/memory.md" if (ROOT / "docs" / "memory.md").exists() else None,
        "pending_inbox_count": pending_inbox_count,
        "intent_brief_present": (ROOT / ".agents" / "templates" / "DEVELOPER-INTENT-BRIEF.md").exists(),
        "missing": missing,
        "skill_resolver": f"python scripts/resolve_skills.py --phase phase-0-intake --track {track_upper} --auto",
    }

    registry_file = ROOT / ".agents" / "skills" / "skill-triggers.json"
    resolver_file = ROOT / "scripts" / "resolve_skills.py"
    if registry_file.exists() and resolver_file.exists():
        scripts_dir = str(ROOT / "scripts")
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        from resolve_skills import resolve_skills

        resolved = resolve_skills(phase="phase-0-intake", track=track_upper, auto_detect=True, project_root=ROOT)
        status["phase_0_skills"] = [s["name"] for s in resolved["active"]]

    if not adapters_synced:
        status["activation_hint"] = (
            "Type 'activate' (or 'activate ca agents' / /activate-ca-agent) in chat, "
            "or run .\\activate-ca-agents.bat / ./activate-ca-agents "
            "(or python scripts/init_project.py --ides auto) in terminal."
        )
    if missing:
        print(f"[session_start] WARN ({framework}): missing {', '.join(missing)}", file=sys.stderr)
    else:
        print(json.dumps(status))
    return 0


if __name__ == "__main__":
    sys.exit(main())
