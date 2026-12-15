#!/usr/bin/env python3
"""Domain-Scope Categorization & Irrelevant File/Folder Pruner.

Reads .agents/domain-scopes.json, categorizes requirements & structure for the
active domain, and safely removes irrelevant domain-scope files/folders in
instantiated/universal projects (never inside the source monorepo).

Usage:
    python scripts/prune_domain_scope.py --domain saas-webapp --dry-run
    python scripts/prune_domain_scope.py --domain ecommerce-brand --apply
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SCOPES_PATH = ROOT / ".agents" / "domain-scopes.json"


def is_source_monorepo(root: Path = ROOT) -> bool:
    parent = root.resolve().parent
    return (
        (parent / "vibe-code-framework").is_dir()
        and (parent / "sdlc-framework").is_dir()
        and (parent / "adlc-framework").is_dir()
    )


def load_scopes() -> dict[str, Any]:
    if not SCOPES_PATH.is_file():
        return {}
    return json.loads(SCOPES_PATH.read_text(encoding="utf-8")).get("domains", {})


def prune_for_domain(domain: str, apply: bool = False, root: Path = ROOT) -> dict[str, Any]:
    scopes = load_scopes()
    if domain not in scopes:
        raise ValueError(f"Unknown domain '{domain}'. Valid: {', '.join(sorted(scopes))}")

    cfg = scopes[domain]
    if is_source_monorepo(root):
        return {
            "domain": domain,
            "skipped_reason": "source_monorepo",
            "removed": [],
            "required_requirements": cfg.get("required_requirements", []),
        }

    targets = list(cfg.get("prune_docs", [])) + list(cfg.get("prune_dirs", [])) + list(cfg.get("prune_scripts", []))
    removed: list[str] = []
    for rel in targets:
        p = root / rel
        if not p.exists():
            continue
        if apply:
            if p.is_dir():
                shutil.rmtree(p)
            else:
                p.unlink()
        removed.append(rel)

    if apply and removed:
        index_file = root / "docs" / "INDEX.md"
        if index_file.is_file():
            lines = index_file.read_text(encoding="utf-8").splitlines()
            filtered = [ln for ln in lines if not any(Path(r).name in ln for r in removed)]
            index_file.write_text("\n".join(filtered) + "\n", encoding="utf-8", newline="\n")

        for fname in (".adlc-sdlc-vibe.json", ".sdd-vibe.json"):
            sf = root / fname
            if sf.is_file():
                try:
                    data = json.loads(sf.read_text(encoding="utf-8"))
                    data["domain"] = domain
                    sf.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")
                except (OSError, json.JSONDecodeError):
                    pass
                break

    return {
        "domain": domain,
        "label": cfg.get("label", domain),
        "applied": apply,
        "removed": removed,
        "required_docs": cfg.get("required_docs", []),
        "required_requirements": cfg.get("required_requirements", []),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Prune irrelevant domain-scope files/folders in universal projects.")
    parser.add_argument("--domain", required=True, help="Domain scope ID")
    parser.add_argument("--apply", action="store_true", help="Actually delete irrelevant domain files (default is preview)")
    parser.add_argument("--dry-run", action="store_true", help="Preview without deleting")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args(argv)

    res = prune_for_domain(args.domain, apply=bool(args.apply and not args.dry_run))
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Domain: {res.get('label', args.domain)} ({args.domain})")
        if res.get("skipped_reason"):
            print(f"  Skipped pruning inside {res['skipped_reason']}.")
        elif res["removed"]:
            verb = "Removed" if res.get("applied") else "Would remove"
            print(f"  {verb} {len(res['removed'])} irrelevant asset(s): {', '.join(res['removed'])}")
        else:
            print("  No irrelevant domain files found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
