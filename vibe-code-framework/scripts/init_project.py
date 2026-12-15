#!/usr/bin/env python3
"""Bootstrap this framework after copying it into a project.

Usage:
    python scripts/init_project.py
    python scripts/init_project.py --ides antigravity,claude
    python scripts/init_project.py --clean-samples --install-git-hooks
    python scripts/init_project.py --dry-run
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def is_source_monorepo(root: Path) -> bool:
    """Return True when running inside the source Agentic-SDD-Vibe monorepo."""
    parent = root.resolve().parent
    return (
        (parent / "vibe-code-framework").is_dir()
        and (parent / "sdlc-framework").is_dir()
        and (parent / "adlc-framework").is_dir()
    )


def prune_unused_ides(root: Path, selected_ides: list[str], dry_run: bool) -> list[str]:
    """Delete unselected IDE adapter folders/files while preserving .agents/, AGENTS.md, and non-IDE .github/."""
    selected = set(selected_ides)
    pruned: list[str] = []
    ide_paths: dict[str, list[Path]] = {
        "claude": [root / ".claude", root / "CLAUDE.md"],
        "codex": [root / ".codex"],
        "cursor": [root / ".cursor"],
        "windsurf": [root / ".windsurf"],
        "antigravity": [root / "GEMINI.md"],
    }
    for ide, targets in ide_paths.items():
        if ide in selected:
            continue
        for target in targets:
            if not target.exists():
                continue
            rel = target.relative_to(root).as_posix()
            if dry_run:
                print(f"[dry-run] prune {rel}")
            elif target.is_dir():
                shutil.rmtree(target)
                print(f"pruned unused IDE folder: {rel}")
            else:
                target.unlink()
                print(f"pruned unused IDE file: {rel}")
            pruned.append(rel)

    if "copilot" not in selected:
        prompts_dir = root / ".github" / "prompts"
        if prompts_dir.is_dir():
            for prompt_file in sorted(prompts_dir.glob("*-ca-agent.prompt.md")):
                rel = prompt_file.relative_to(root).as_posix()
                if dry_run:
                    print(f"[dry-run] prune {rel}")
                else:
                    prompt_file.unlink()
                    print(f"pruned unused IDE prompt: {rel}")
                pruned.append(rel)
            if not dry_run and not any(prompts_dir.iterdir()):
                prompts_dir.rmdir()
                gh_dir = root / ".github"
                if gh_dir.is_dir() and not any(gh_dir.iterdir()):
                    gh_dir.rmdir()
    return pruned


def find_git_root(start: Path) -> Path | None:
    cur = start.resolve()
    for parent in (cur, *cur.parents):
        if (parent / ".git").exists():
            return parent
    return None


def clean_samples(dry_run: bool) -> None:
    targets = [
        ROOT / "docs" / "features" / "001-example-feature",
        ROOT / "docs" / "features" / "002-student-enrollment.md",
        ROOT / "docs" / "approvals" / "APR-SAMPLE-001.md",
    ]
    for path in targets:
        if not path.exists():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if dry_run:
            print(f"[dry-run] remove {rel}")
            continue
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()
        print(f"removed sample: {rel}")

    spec = ROOT / "docs" / "spec.md"
    if spec.exists():
        text = spec.read_text(encoding="utf-8").replace("\r\n", "\n")
        cleaned = re.sub(r"^\| FEAT-00[12] \|.*\n", "", text, flags=re.M)
        if cleaned != text:
            if dry_run:
                print("[dry-run] remove sample rows from docs/spec.md")
            else:
                spec.write_text(cleaned, encoding="utf-8", newline="\n")
                print("cleaned sample rows from docs/spec.md")

    db_dir = ROOT / "project-dashboard" / "backend" / "data"
    if db_dir.exists():
        for db_file in db_dir.glob("*.db*"):
            rel = db_file.relative_to(ROOT).as_posix()
            if dry_run:
                print(f"[dry-run] reset dashboard db {rel}")
            else:
                db_file.unlink()
                print(f"reset dashboard db: {rel}")


def install_git_hooks(git_root: Path | None, dry_run: bool) -> None:
    if git_root is None:
        print("WARN: no .git directory found; run 'git init' first to install git hooks.")
        return
    hook = git_root / ".git" / "hooks" / "pre-commit"
    rel_root = ROOT.relative_to(git_root).as_posix() if ROOT != git_root else "."
    prefix = "" if rel_root == "." else f'cd "{rel_root}" && '
    script = (
        "#!/bin/sh\n"
        f"{prefix}python scripts/check_docs.py || exit 1\n"
        f"{prefix}python scripts/manifest.py --check || exit 1\n"
    )
    if dry_run:
        print(f"[dry-run] write {hook}")
        return
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(script, encoding="utf-8", newline="\n")
    try:
        hook.chmod(0o755)
    except OSError:
        pass
    print(f"installed pre-commit hook: {hook}")


def _write_config_from_template(
    root: Path, tpl_name: str, dst_name: str, fallback: str, dry_run: bool, created: list[str]
) -> None:
    target = root / dst_name
    if target.exists():
        return
    tpl = root / ".agents" / "templates" / "configs" / tpl_name
    content = tpl.read_text(encoding="utf-8") if tpl.is_file() else fallback
    if dry_run:
        print(f"[dry-run] create {dst_name}")
    else:
        target.write_text(content.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    created.append(dst_name)


def generate_runtime_configs(root: Path, dry_run: bool = False, install_precommit: bool = False) -> list[str]:
    """Create Prettier, ESLint, EditorConfig, and pre-commit configs at runtime ONLY when required."""
    if is_source_monorepo(root):
        return []
    created: list[str] = []
    has_js_ts = (root / "package.json").is_file() or (root / "tsconfig.json").is_file() or any(
        (root / d).is_dir() for d in ("src", "app", "pages", "components")
    )
    if has_js_ts:
        _write_config_from_template(
            root,
            "prettierrc.json",
            ".prettierrc",
            json.dumps({"semi": True, "singleQuote": True, "trailingComma": "es5", "printWidth": 120}, indent=2) + "\n",
            dry_run,
            created,
        )
        _write_config_from_template(
            root,
            "prettierignore",
            ".prettierignore",
            "node_modules/\ndist/\nbuild/\n.next/\nlogs/\ntask-tracker/\n",
            dry_run,
            created,
        )
        _write_config_from_template(
            root,
            "eslintrc.json",
            ".eslintrc.json",
            json.dumps({"env": {"node": True, "es2022": True}, "parserOptions": {"ecmaVersion": 2022}}, indent=2) + "\n",
            dry_run,
            created,
        )
    if (root / ".git").exists() or install_precommit:
        _write_config_from_template(
            root,
            "pre-commit-config.yaml",
            ".pre-commit-config.yaml",
            "repos:\n  - repo: local\n    hooks:\n      - id: check-docs\n        name: Docs check\n        entry: python scripts/check_docs.py\n        language: system\n        pass_filenames: false\n",
            dry_run,
            created,
        )
    _write_config_from_template(
        root,
        "editorconfig",
        ".editorconfig",
        "root = true\n\n[*]\ncharset = utf-8\nend_of_line = lf\ninsert_final_newline = true\nindent_style = space\nindent_size = 2\n",
        dry_run,
        created,
    )
    return created


def ensure_universal_state(root: Path, domain: str | None, dry_run: bool) -> None:
    """Create or update .adlc-sdlc-vibe.json for universal/renamed projects and activate JIT."""
    if is_source_monorepo(root):
        return
    mode = "sdlc"
    if (root / "docs" / "adlc.md").is_file() or (root / "docs" / "agents").is_dir():
        mode = "adlc"
    elif (root / "docs" / "vibe.md").is_file() or not (root / "docs" / "spec.md").is_file():
        mode = "vibe"
    state_file = root / ".adlc-sdlc-vibe.json"
    payload: dict[str, object] = {}
    if state_file.is_file():
        try:
            payload = json.loads(state_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            payload = {}
    payload.update(
        {
            "framework": "agentic-sdd-vibe",
            "project_type": "universal",
            "mode": payload.get("mode", mode),
            "jit_activated": True,
            "activated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
    )
    if domain:
        payload["domain"] = domain.strip().lower()
    if dry_run:
        print(f"[dry-run] write {state_file.name}")
    else:
        state_file.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")


def ensure_universal_runtime(dry_run: bool) -> None:
    logs_dir = ROOT / "logs"
    gitkeep = logs_dir / ".gitkeep"
    if not gitkeep.exists():
        if dry_run:
            print("[dry-run] create logs/.gitkeep")
        else:
            logs_dir.mkdir(parents=True, exist_ok=True)
            gitkeep.write_text("", encoding="utf-8")
            print("created logs/.gitkeep")

    backend_dir = ROOT / "project-dashboard" / "backend"
    env_example = backend_dir / ".env.example"
    env_file = backend_dir / ".env"
    if env_example.exists() and not env_file.exists():
        if dry_run:
            print("[dry-run] create project-dashboard/backend/.env from .env.example")
        else:
            shutil.copyfile(env_example, env_file)
            print("created project-dashboard/backend/.env from .env.example")


def run_wizard() -> tuple[str, bool]:
    """Interactive 3-question onboarding wizard returning (ides, minimal)."""
    print("\n=== Agentic-SDD-Vibe Onboarding Wizard ===")
    ide_ans = input("1. Target IDEs [antigravity/claude/cursor/windsurf/codex/copilot/all] (default: all): ").strip()
    ides = ide_ans or "all"
    mode_ans = input("2. Onboarding profile? [1] Minimal Core Commands (Recommended)  [2] Full Command Suite (default: 1): ").strip()
    minimal = mode_ans != "2"
    clean_ans = input("3. Print first starter prompt after setup? [Y/n] (default: Y): ").strip().lower()
    if clean_ans in ("", "y", "yes"):
        print("\nStarter Prompt to paste in your AI chat:")
        print('  "/plan-ca-agent Design the domain model, HLD/LLD, and Stage-A UI shell for <your app>."')
    print("==========================================\n")
    return ides, minimal


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Initialize framework in a target project.")
    parser.add_argument("--ides", default="all", help="Comma-separated IDEs for sync_ide_adapters.py (or 'all' / 'auto')")
    parser.add_argument("--domain", help="Project domain scope (saas-webapp, ecommerce-brand, website-landing, software-app, ai-agents-rag, ml-llm-cv, os-systems)")
    parser.add_argument("--minimal", action="store_true", help="Sync only Core onboarding commands")
    parser.add_argument("--wizard", action="store_true", help="Run interactive 3-question onboarding wizard")
    parser.add_argument("--clean-samples", action="store_true", help="Remove sample features and sample approvals")
    parser.add_argument("--keep-samples", action="store_true", help="Keep sample features and sample approvals")
    parser.add_argument("--prune", action="store_true", help="Prune unselected IDE adapter folders/files")
    parser.add_argument("--no-prune", action="store_true", help="Keep unselected IDE adapter folders/files and samples")
    parser.add_argument("--install-git-hooks", action="store_true", help="Opt-in: install .git/hooks/pre-commit runner")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without modifying files")
    args = parser.parse_args(argv)

    if args.wizard:
        args.ides, wiz_minimal = run_wizard()
        if wiz_minimal:
            args.minimal = True

    git_root = find_git_root(ROOT)
    if git_root and git_root != ROOT:
        print(
            f"WARN: .git root is '{git_root}', not '{ROOT}'. "
            "IDEs discover .agents/ at the workspace/git root; copy .agents/ to the project root if slash commands or skills do not appear.",
            file=sys.stderr,
        )

    ides_arg = "all" if args.ides.strip().lower() == "auto" else args.ides
    sync_cmd = [sys.executable, str(ROOT / "scripts" / "sync_ide_adapters.py"), "--ides", ides_arg]
    if args.minimal:
        sync_cmd.append("--minimal")
    if args.dry_run:
        sync_cmd.append("--dry-run")
    subprocess.run(sync_cmd, cwd=ROOT, check=True)

    ensure_universal_runtime(args.dry_run)
    generate_runtime_configs(ROOT, args.dry_run, install_precommit=args.install_git_hooks)
    ensure_universal_state(ROOT, args.domain, args.dry_run)

    # Activate JIT skill resolution & model/effort routing during activation
    if not args.dry_run and (ROOT / "scripts" / "resolve_skills.py").is_file():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "resolve_skills.py"), "--phase", "phase-0-intake", "--auto"], cwd=ROOT, check=False)

    in_monorepo = is_source_monorepo(ROOT)
    ides_lower = args.ides.strip().lower()
    if args.clean_samples:
        clean_samples(args.dry_run)

    # Only prune unselected IDEs if explicitly requested with --prune (runtime-only philosophy)
    if in_monorepo:
        print("[prune] skipped inside source Agentic-SDD-Vibe repository")
    elif args.prune and not args.no_prune and ides_lower != "all":
        selected_ides = [x.strip().lower() for x in ides_lower.split(",") if x.strip()]
        prune_unused_ides(ROOT, selected_ides, args.dry_run)

    if args.install_git_hooks:
        install_git_hooks(git_root, args.dry_run)

    if not args.dry_run:
        subprocess.run([sys.executable, str(ROOT / "scripts" / "check_docs.py")], cwd=ROOT, check=True)
    print("init_project: OK")
    print("All set! Your Vibe-Code codebase is ready. Start developing with /plan-ca-agent, plain-English prompts, or /dashboard-ca-agent (run --clean-samples anytime to remove samples).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
