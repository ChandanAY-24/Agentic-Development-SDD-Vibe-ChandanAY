#!/usr/bin/env python3
"""Permission-gated JIT External Skill Checker & Installer.

Checks whether recommended external GitHub skills (e.g. diagram-design,
vercel-agent-skills, astryx, 21st-dev, claude-frontend-design, grill-me)
are installed locally; asks developer permission before installing.

Usage:
    python scripts/external_skills.py check --surface landing,home,login,architecture
    python scripts/external_skills.py request-install --skill diagram-design
    python scripts/external_skills.py install --skill diagram-design --approved
"""
from __future__ import annotations

import argparse
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = ROOT / ".agents" / "skills" / "external-skills-registry.json"
DOMAIN_SCOPES_PATH = ROOT / ".agents" / "domain-scopes.json"


def load_registry() -> dict[str, Any]:
    if not REGISTRY_PATH.is_file():
        return {"skills": {}, "component_and_icon_repositories": [], "inspiration_references": []}
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def load_domain_scope(domain: str, project_root: Path = ROOT) -> dict[str, Any]:
    scopes_path = project_root / ".agents" / "domain-scopes.json"
    if not scopes_path.is_file():
        return {}
    data = json.loads(scopes_path.read_text(encoding="utf-8"))
    return data.get("domains", {}).get(domain, {})


def find_local_skill(local_names: list[str], project_root: Path = ROOT, home_dir: Path | None = None) -> Path | None:
    home = home_dir if home_dir is not None else Path.home()
    roots = [
        project_root / ".agents" / "skills",
        project_root / ".claude" / "skills",
        home / ".agents" / "skills",
        home / ".claude" / "skills",
        home / ".gemini" / "config" / "plugins",
    ]
    for name in local_names:
        for base in roots:
            candidate = base / name / "SKILL.md"
            if candidate.is_file():
                return candidate
        # Check nested plugin skills under ~/.gemini/config/plugins/*/skills/<name>/SKILL.md
        plugins_dir = home / ".gemini" / "config" / "plugins"
        if plugins_dir.is_dir():
            for match in plugins_dir.glob(f"*/skills/{name}/SKILL.md"):
                if match.is_file():
                    return match
    return None


def check_skills(surfaces: list[str] | None = None, project_root: Path = ROOT) -> dict[str, Any]:
    reg = load_registry()
    skills = reg.get("skills", {})
    surface_set = {s.strip().lower() for s in (surfaces or []) if s.strip()}

    installed: list[dict[str, str]] = []
    missing: list[dict[str, str]] = []

    for sid, cfg in skills.items():
        skill_surfaces = {s.lower() for s in cfg.get("surfaces", [])}
        if surface_set and not (surface_set & skill_surfaces):
            continue
        found = find_local_skill(cfg.get("local_names", [sid]), project_root=project_root)
        entry = {
            "id": sid,
            "repo": cfg.get("repo", ""),
            "url": cfg.get("url", ""),
            "install_cmd": cfg.get("install_cmd", ""),
            "why_now": cfg.get("why_now", ""),
        }
        if found is not None:
            entry["path"] = str(found)
            installed.append(entry)
        else:
            missing.append(entry)

    return {
        "installed": installed,
        "missing": missing,
        "component_and_icon_repositories": reg.get("component_and_icon_repositories", []),
        "inspiration_references": reg.get("inspiration_references", []),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Permission-gated JIT External Skill Checker & Installer.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_check = sub.add_parser("check", help="Check installed vs missing external skills")
    p_check.add_argument("--surface", default="", help="Comma-separated surfaces (e.g. landing,home,login,pricing,catalog,checkout,detail-view,settings,billing,admin,search,icons)")
    p_check.add_argument("--domain", default="", help="Domain scope key from .agents/domain-scopes.json (e.g. saas-webapp, ecommerce-brand)")
    p_check.add_argument("--include-icons", action="store_true", help="Include icon library references in output")
    p_check.add_argument("--json", action="store_true", help="Output JSON")

    p_req = sub.add_parser("request-install", help="Print developer permission request for a skill")
    p_req.add_argument("--skill", required=True, help="Skill ID from external-skills-registry.json")

    p_inst = sub.add_parser("install", help="Install an external skill ONLY with --approved")
    p_inst.add_argument("--skill", required=True, help="Skill ID from external-skills-registry.json")
    p_inst.add_argument("--approved", action="store_true", help="Explicit developer approval flag")

    args = parser.parse_args(argv)
    reg = load_registry()
    skills = reg.get("skills", {})

    if args.cmd == "check":
        surfaces = [s.strip() for s in args.surface.split(",") if s.strip()] if args.surface else []
        domain_cfg: dict[str, Any] = {}
        if args.domain:
            domain_cfg = load_domain_scope(args.domain, project_root=ROOT)
            if not domain_cfg:
                print(f"ERROR: unknown domain '{args.domain}'. Check .agents/domain-scopes.json.", file=sys.stderr)
                return 1
            for s in domain_cfg.get("design_surfaces", []):
                if s not in surfaces:
                    surfaces.append(s)
        if args.include_icons and "icons" not in surfaces:
            surfaces.append("icons")
        res = check_skills(surfaces=surfaces or None, project_root=ROOT)
        if domain_cfg:
            res["domain"] = args.domain
            res["design_surfaces"] = domain_cfg.get("design_surfaces", [])
            res["required_components"] = domain_cfg.get("required_components", [])
            res["icon_strategy"] = domain_cfg.get("icon_strategy", "")
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            if domain_cfg:
                print(f"Domain ({args.domain}): surfaces={', '.join(res['design_surfaces'])}")
            print(f"Installed ({len(res['installed'])}): {', '.join(s['id'] for s in res['installed']) or 'none'}")
            print(f"Missing ({len(res['missing'])}):   {', '.join(s['id'] for s in res['missing']) or 'none'}")
            for m in res["missing"]:
                print(f"  - {m['id']} ({m['repo']}): {m['why_now']}")
                print(f"    Ask developer permission before running: {m['install_cmd']}")
            if args.include_icons or "icons" in surfaces:
                icons = [r for r in res.get("component_and_icon_repositories", []) if r.get("category") == "icons"]
                if icons:
                    print("Icon References: " + ", ".join(f"{i['id']} ({i['repo']})" for i in icons))
        return 0

    if args.skill not in skills:
        print(f"ERROR: unknown skill '{args.skill}'. Available: {', '.join(sorted(skills))}", file=sys.stderr)
        return 1

    cfg = skills[args.skill]
    if args.cmd == "request-install":
        print(f"DEVELOPER PERMISSION REQUIRED to install external skill '{args.skill}':")
        print(f"  Source:  {cfg.get('url')}")
        print(f"  Why Now: {cfg.get('why_now')}")
        print(f"  Command: {cfg.get('install_cmd')}")
        print("  Note:    External skill will be vetted before execution.")
        return 0

    if args.cmd == "install":
        if not args.approved:
            print("BLOCKED: --approved is required. Ask the developer for permission first.", file=sys.stderr)
            return 2
        cmd = cfg.get("install_cmd", "").strip()
        argv = shlex.split(cmd)
        if not argv:
            print(f"ERROR: empty install_cmd for '{args.skill}'.", file=sys.stderr)
            return 1
        if argv[0] == "npx" and shutil.which("npx.cmd"):
            argv[0] = "npx.cmd"
        print(f"Installing '{args.skill}' from {cfg.get('repo')}...")
        proc = subprocess.run(argv, cwd=ROOT)
        return proc.returncode

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
