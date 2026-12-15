#!/usr/bin/env python3
"""Deterministic Skill Trigger Resolver for SDD-Vibe.

Resolves which core skills should be active vs. dormant for a given
phase, *-ca-agent command, lifecycle track (SDLC/ADLC/HYBRID), FDE overlay,
or edited file path using .agents/skills/skill-triggers.json.

Usage:
    python scripts/resolve_skills.py --command /tdd-ca-agent --track SDLC
    python scripts/resolve_skills.py --phase phase-1-plan --track ADLC --fde
    python scripts/resolve_skills.py --file docs/features/001-auth.md --json
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / ".agents" / "skills" / "skill-triggers.json"
MANIFEST_FILES = (
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "go.mod",
    "Cargo.toml",
    "pom.xml",
    "pubspec.yaml",
    "Dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
)
STACK_DIRS = ("tests", "agents", "k8s", "kubernetes", "prisma", "alembic", "migrations", ".github/workflows")

DOMAIN_TRACK_MAP: dict[str, dict[str, Any]] = {
    "saas": {"canonical": "SaaS & Web Apps", "recommended_track": "SDLC", "teams": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},
    "ecommerce": {"canonical": "E-commerce & Brand/Product/Service", "recommended_track": "SDLC", "teams": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},
    "brand": {"canonical": "E-commerce & Brand/Product/Service", "recommended_track": "SDLC", "teams": [1, 2, 3, 11, 12, 13, 14]},
    "software": {"canonical": "Software & App Development", "recommended_track": "SDLC", "teams": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14]},
    "app": {"canonical": "Software & App Development", "recommended_track": "SDLC", "teams": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 14]},
    "ml": {"canonical": "ML / Deep Learning / Data Science", "recommended_track": "HYBRID", "teams": [1, 2, 4, 5, 7, 8, 9, 10, 11, 12, 14]},
    "agents": {"canonical": "Agents Creations", "recommended_track": "ADLC", "teams": [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 14]},
    "llm": {"canonical": "LLMs Model Making, Fine-Tuning, Features Engineering & Mapping", "recommended_track": "ADLC", "teams": [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14], "docs": ["docs/llm-fine-tuning.md", "docs/feature-engineering.md"]},
    "fine-tuning": {"canonical": "LLMs Model Making, Fine-Tuning, Features Engineering & Mapping", "recommended_track": "ADLC", "teams": [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14], "docs": ["docs/llm-fine-tuning.md", "docs/feature-engineering.md"]},
    "feature-engineering": {"canonical": "LLMs Model Making, Fine-Tuning, Features Engineering & Mapping", "recommended_track": "HYBRID", "teams": [1, 2, 4, 5, 7, 8, 9, 10, 11, 12, 14], "docs": ["docs/feature-engineering.md"]},
    "aiml": {"canonical": "AI / ML Development", "recommended_track": "HYBRID", "teams": [1, 2, 4, 5, 7, 8, 9, 10, 11, 12, 14], "docs": ["docs/feature-engineering.md"]},
    "genai": {"canonical": "Generative AI Development", "recommended_track": "HYBRID", "teams": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14], "docs": ["docs/llm-fine-tuning.md"]},
    "automation": {"canonical": "AI Automations", "recommended_track": "ADLC", "teams": [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 14]},
    "cv": {"canonical": "Computer Vision (CV)", "recommended_track": "HYBRID", "teams": [1, 2, 4, 5, 7, 8, 9, 10, 11, 14]},
    "os": {"canonical": "Operating System (OS) & Systems", "recommended_track": "SDLC", "teams": [1, 2, 4, 5, 6, 7, 8, 11, 14]},
}


def load_registry(registry_path: Path = REGISTRY_PATH) -> dict[str, Any]:
    """Load the machine-readable skill trigger registry safely."""
    if not registry_path.is_file():
        return {"schema_version": "1.0.0", "phases": [], "skills": {}, "team_mapping": {}, "command_team_map": {}}
    try:
        return json.loads(registry_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"schema_version": "1.0.0", "phases": [], "skills": {}, "team_mapping": {}, "command_team_map": {}}


def detect_project_context(project_root: Path = ROOT) -> dict[str, Any]:
    """Detect lifecycle track, FDE overlay, domain, and universal stack signals from any project."""
    detected_track: str | None = None
    detected_fde = False
    detected_domain: str | None = None
    signals: set[str] = set()

    for fname in (".adlc-sdlc-vibe.json", ".sdd-vibe.json"):
        state_file = project_root / fname
        if state_file.is_file():
            try:
                state = json.loads(state_file.read_text(encoding="utf-8"))
                mode = str(state.get("mode", "")).strip().upper()
                if mode in ("VIBE", "SDLC", "ADLC", "HYBRID"):
                    detected_track = mode
                if state.get("fde"):
                    detected_fde = True
                if isinstance(state.get("domain"), str) and state["domain"].strip():
                    detected_domain = state["domain"].strip().lower()
                break
            except (OSError, json.JSONDecodeError):
                pass

    if detected_track is None:
        if (project_root / "docs" / "adlc.md").is_file() or (project_root / "agents").is_dir():
            detected_track = "ADLC"
        elif (project_root / "docs" / "spec.md").is_file():
            detected_track = "SDLC"
        elif project_root.name == "vibe-code-framework":
            detected_track = "VIBE"

    corpus_parts: list[str] = []
    for name in MANIFEST_FILES:
        p = project_root / name
        if p.is_file():
            signals.add(name.lower())
            try:
                corpus_parts.append(p.read_text(encoding="utf-8", errors="ignore").lower())
            except OSError:
                pass
    for d in STACK_DIRS:
        if (project_root / d).is_dir():
            signals.add(f"{d.lower()}/")
            signals.add(d.lower())
    if (project_root / "index.html").is_file():
        signals.add("index.html")
    if (project_root / "vercel.json").is_file():
        signals.add("vercel.json")

    corpus = "\n".join(corpus_parts)
    for token in re.findall(r"[a-z0-9][a-z0-9._-]{1,40}", corpus):
        signals.add(token)

    return {
        "track": detected_track,
        "fde": detected_fde,
        "domain": detected_domain,
        "signals": sorted(signals),
    }


def _normalize_command(command: str | None) -> str | None:
    if not command:
        return None
    cmd = command.strip()
    return cmd if cmd.startswith("/") else f"/{cmd}"


def _normalize_rel_path(file_path: str) -> str:
    norm = file_path.strip().replace("\\", "/")
    root_posix = ROOT.as_posix().rstrip("/") + "/"
    if norm.lower().startswith(root_posix.lower()):
        norm = norm[len(root_posix):]
    return norm.lstrip("./")


def _matches_file(file_path: str, globs: list[str]) -> bool:
    if not globs:
        return False
    norm = _normalize_rel_path(file_path).lower()
    basename = Path(norm).name
    for raw_pattern in globs:
        pattern = raw_pattern.lower()
        if fnmatch.fnmatch(norm, pattern) or fnmatch.fnmatch(basename, pattern):
            return True
        if pattern.endswith("/**"):
            prefix = pattern[:-3].rstrip("/")
            if norm.startswith(prefix + "/") or norm == prefix:
                return True
    return False


def _matches_query(query: str | None, keywords: list[str]) -> str | None:
    if not query or not keywords:
        return None
    q_lower = query.lower()
    for kw in keywords:
        kw_l = kw.strip().lower()
        if not kw_l:
            continue
        if len(kw_l) <= 3:
            if re.search(rf"(?<![a-z0-9]){re.escape(kw_l)}(?![a-z0-9])", q_lower):
                return kw
        elif kw_l in q_lower:
            return kw
    return None


def _normalize_team(team: str | None) -> str | None:
    if not team:
        return None
    t = team.strip().lower()
    if t.isdigit():
        return f"team-{t}"
    return t if t.startswith("team-") else f"team-{t}"


def resolve_skills(
    *,
    phase: str | None = None,
    command: str | None = None,
    team: str | None = None,
    domain: str | None = None,
    track: str | None = None,
    fde: bool = False,
    files: list[str] | None = None,
    query: str | None = None,
    auto_detect: bool = False,
    project_root: Path = ROOT,
    registry: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Partition all registered skills into active/dormant and attach 1:1 team & best git refs."""
    reg = registry if registry is not None else load_registry(project_root / ".agents" / "skills" / "skill-triggers.json")
    skills_map: dict[str, dict[str, Any]] = reg.get("skills", {})
    team_map: dict[str, dict[str, Any]] = reg.get("team_mapping", {})
    cmd_team_map: dict[str, dict[str, Any]] = reg.get("command_team_map", {})

    proj_ctx = detect_project_context(project_root) if (auto_detect or track is None) else {"track": None, "fde": False, "domain": None, "signals": []}
    norm_cmd = _normalize_command(command)
    norm_team = _normalize_team(team)
    norm_domain = (domain.strip().lower() if domain else None) or proj_ctx.get("domain")
    domain_context = {"domain_key": norm_domain, **DOMAIN_TRACK_MAP[norm_domain]} if norm_domain and norm_domain in DOMAIN_TRACK_MAP else None
    effective_fde = fde or bool(proj_ctx.get("fde"))
    if track:
        norm_track = track.upper()
    elif domain_context:
        norm_track = domain_context["recommended_track"]
    elif proj_ctx.get("track"):
        norm_track = str(proj_ctx["track"]).upper()
    else:
        norm_track = "SDLC"
    file_list = [f for f in (files or []) if f]
    detected_signals = set(proj_ctx.get("signals", [])) if auto_detect else set()

    # Resolve team_context & best_git_refs
    team_context: dict[str, Any] | None = None
    best_git_refs: list[dict[str, Any]] = []
    effective_commands: list[str] = [norm_cmd] if norm_cmd else []

    if norm_team and norm_team in team_map:
        tcfg = team_map[norm_team]
        team_context = {"team_id": norm_team, **tcfg}
        if tcfg.get("best_git_ref"):
            best_git_refs.append(tcfg["best_git_ref"])
        if not norm_cmd:
            effective_commands.extend(tcfg.get("paired_commands", []))
    elif norm_cmd and norm_cmd in cmd_team_map:
        ccfg = cmd_team_map[norm_cmd]
        team_context = {"command": norm_cmd, **ccfg}
        if ccfg.get("best_git_ref"):
            best_git_refs.append(ccfg["best_git_ref"])
    elif norm_cmd:
        for tid, tcfg in team_map.items():
            if (tcfg.get("command") or "").strip().lower() == norm_cmd.lower():
                team_context = {"team_id": tid, **tcfg}
                if tcfg.get("best_git_ref"):
                    best_git_refs.append(tcfg["best_git_ref"])
                effective_commands.extend(tcfg.get("paired_commands", []))
                break

    active: list[dict[str, Any]] = []
    dormant: list[dict[str, Any]] = []

    for name, cfg in skills_map.items():
        allowed_tracks = [t.upper() for t in cfg.get("tracks", ["SDLC", "ADLC", "HYBRID"])]
        req_overlay = cfg.get("requires_overlay")
        mode = cfg.get("mode", "mode-1-auto")

        # Gate 1: Track & FDE overlay eligibility
        if norm_track not in allowed_tracks:
            dormant.append({"name": name, "reason": f"Track {norm_track} not in {allowed_tracks}"})
            continue
        if req_overlay == "FDE" and not effective_fde:
            dormant.append({"name": name, "reason": "Requires FDE overlay (--fde)"})
            continue

        # Gate 2: Explicit-only skills (Mode 3) trigger on /team-ecosystem-ca-agent or --team
        if mode == "mode-3-explicit":
            if (norm_cmd and norm_cmd in cfg.get("commands", [])) or (norm_team and norm_team in team_map):
                reason = f"Explicit team {norm_team}" if norm_team else f"Explicit command {norm_cmd}"
                active.append(_build_entry(name, cfg, reason, project_root=project_root))
            else:
                dormant.append({"name": name, "reason": "Mode 3 explicit-only (requires /team-ecosystem-ca-agent or /team-N-ca-agent)"})
            continue

        # Gate 3: Match command(s), phase, file globs, demand query, or auto-detected stack signals
        reasons: list[str] = []
        for cmd in effective_commands:
            if cmd in cfg.get("commands", []):
                reasons.append(f"command {cmd}")
                break
        if phase and phase in cfg.get("phases", []):
            reasons.append(f"phase {phase}")
        for fp in file_list:
            if _matches_file(fp, cfg.get("file_globs", [])):
                reasons.append(f"file {_normalize_rel_path(fp)}")
                break
        matched_kw = _matches_query(query, cfg.get("demand_keywords", []))
        if matched_kw:
            reasons.append(f"demand '{matched_kw}'")
        if auto_detect and detected_signals:
            for sig in cfg.get("stack_signals", []):
                if sig.lower() in detected_signals:
                    reasons.append(f"stack '{sig}'")
                    break

        if reasons:
            active.append(_build_entry(name, cfg, ", ".join(reasons), project_root=project_root))
        else:
            dormant.append({"name": name, "reason": "No matching phase, command, file, or project-demand trigger"})

    active.sort(key=lambda item: (item["priority"], item["name"]))
    dormant.sort(key=lambda item: item["name"])

    return {
        "track": norm_track,
        "domain_context": domain_context,
        "context": {
            "phase": phase,
            "command": norm_cmd,
            "team": norm_team,
            "domain": norm_domain,
            "track": norm_track,
            "fde": effective_fde,
            "files": [_normalize_rel_path(f) for f in file_list],
            "query": query,
            "auto_detect": auto_detect,
        },
        "team_context": team_context,
        "best_git_refs": best_git_refs,
        "active": active,
        "dormant": dormant,
    }


def _build_entry(name: str, cfg: dict[str, Any], matched_by: str, project_root: Path = ROOT) -> dict[str, Any]:
    skill_rel = f".agents/skills/{name}/SKILL.md"
    return {
        "name": name,
        "skill_path": skill_rel,
        "available": (project_root / skill_rel).is_file(),
        "mode": cfg.get("mode", "mode-1-auto"),
        "priority": int(cfg.get("priority", 100)),
        "matched_by": matched_by,
        "why_now": cfg.get("why_now", ""),
    }


def resolve_for_file(file_path: str, track: str | None = None, fde: bool = False, project_root: Path = ROOT) -> list[dict[str, Any]]:
    """Convenience helper for PostToolUse hooks to resolve file-triggered skills."""
    result = resolve_skills(track=track, fde=fde, files=[file_path], project_root=project_root)
    return result["active"]


def format_disclosure(result: dict[str, Any]) -> str:
    """Format active skills, team context, and Rank #1 GitHub references."""
    lines: list[str] = []
    dc = result.get("domain_context")
    if dc:
        lines.append(
            f"Domain Track: {dc['canonical']} ({dc['domain_key']}) | "
            f"Recommended Lifecycle: {dc['recommended_track']} | Eligible Teams: {dc['teams']}"
        )
    tc = result.get("team_context")
    if tc:
        label = tc.get("team_name") or tc.get("command")
        playbook = tc.get("playbook", "")
        lines.append(f"Team Context: {label} | Playbook: {playbook}")
    for ref in result.get("best_git_refs", []):
        lines.append(
            f"Best Git Reference: {ref['repo']} ({ref['url']}) [{ref['tier']}] — {ref['reason']}"
        )
    for item in result["active"]:
        mode_label = "Mode 3 (developer-instructed)" if item["mode"] == "mode-3-explicit" else "Mode 1"
        lines.append(
            f"Skill: {item['name']} | Ecosystem: Core | Why Now: {item['why_now']} "
            f"({item['matched_by']}) | Mode: {mode_label}"
        )
    if not result["active"]:
        lines.append("No Core skills matched the provided context.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve active SDD-Vibe skills for the current context.")
    parser.add_argument("--phase", help="SDD-Vibe phase (e.g. phase-1-plan)")
    parser.add_argument("--command", help="Slash command (e.g. /tdd-ca-agent)")
    parser.add_argument("--team", help="Agentic ecosystem team (e.g. team-4 or 4)")
    parser.add_argument("--domain", help="Domain track (e.g. saas, agents, llm, aiml, genai, automation, cv, os)")
    parser.add_argument("--track", default=None, choices=["VIBE", "SDLC", "ADLC", "HYBRID"], help="Lifecycle track")
    parser.add_argument("--fde", action="store_true", help="Enable FDE overlay")
    parser.add_argument("--file", action="append", dest="files", default=[], help="Modified or inspected file path")
    parser.add_argument("--query", help="Natural-language task or demand description for JIT matching")
    parser.add_argument("--auto", action="store_true", help="Auto-detect universal project stack & track signals")
    parser.add_argument("--root", help="Project root directory (defaults to framework/repo root)")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args(argv)

    proj_root = Path(args.root).resolve() if args.root else ROOT
    result = resolve_skills(
        phase=args.phase,
        command=args.command,
        team=args.team,
        domain=args.domain,
        track=args.track,
        fde=args.fde,
        files=args.files,
        query=args.query,
        auto_detect=args.auto,
        project_root=proj_root,
    )
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_disclosure(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
