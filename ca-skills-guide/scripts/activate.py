#!/usr/bin/env python3
"""Universal zero-dependency activator for ca-skills-guide (Vibe / SDLC / ADLC).

Usage:
    python activate.py --mode auto
    python activate.py --mode sdlc --ides all
    python activate.py --mode adlc --target /path/to/repo --dry-run
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
TEMPLATES_DIR = SKILL_DIR / "templates"
BUNDLES_DIR = SKILL_DIR / "bundles"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import sync_ide  # type: ignore[import-not-found]  # noqa: E402

AI_SIGNALS = (
    "langchain",
    "langgraph",
    "openai",
    "anthropic",
    "google-generativeai",
    "google-genai",
    "transformers",
    "torch",
    "chromadb",
    "pinecone",
    "fastmcp",
    "mcp",
)
SDLC_SIGNALS = (
    "pytest",
    "jest",
    "vitest",
    "express",
    "fastapi",
    "django",
    "flask",
    "prisma",
    "sqlalchemy",
    "sequelize",
    "spring-boot",
)
MANIFEST_FILES = (
    "package.json",
    "pyproject.toml",
    "requirements.txt",
    "go.mod",
    "Cargo.toml",
    "pom.xml",
    "pubspec.yaml",
)


def find_state_file(host_root: Path) -> Path | None:
    """Return .adlc-sdlc-vibe.json (or legacy .sdd-vibe.json) if present."""
    for name in (".adlc-sdlc-vibe.json", ".sdd-vibe.json"):
        candidate = host_root / name
        if candidate.is_file():
            return candidate
    return None


def detect_mode(host_root: Path) -> str:
    """Heuristically detect vibe, sdlc, or adlc from repository signals."""
    state_file = find_state_file(host_root)
    if state_file is not None:
        try:
            data = json.loads(state_file.read_text(encoding="utf-8"))
            if data.get("mode") in ("vibe", "sdlc", "adlc"):
                return str(data["mode"])
        except (OSError, json.JSONDecodeError):
            pass

    corpus_parts: list[str] = []
    for name in MANIFEST_FILES:
        p = host_root / name
        if p.is_file():
            try:
                corpus_parts.append(p.read_text(encoding="utf-8", errors="ignore").lower())
            except OSError:
                pass
    corpus = "\n".join(corpus_parts)

    if any(sig in corpus for sig in AI_SIGNALS) or (host_root / "agents").is_dir():
        return "adlc"
    if any(sig in corpus for sig in SDLC_SIGNALS) or (host_root / "tests").is_dir() or (host_root / "Dockerfile").is_file():
        return "sdlc"
    if (host_root / "index.html").is_file() and not corpus.strip():
        return "vibe"
    return "sdlc"


def render_template(template_name: str, context: dict[str, str]) -> str:
    raw = (TEMPLATES_DIR / template_name).read_text(encoding="utf-8")
    for key, val in context.items():
        raw = raw.replace(f"{{{key}}}", val)
    return raw.replace("\r\n", "\n")


def write_if_needed(path: Path, content: str, force: bool, dry_run: bool) -> str:
    if path.exists() and not force:
        return "kept"
    if dry_run:
        action = "overwrite" if path.exists() else "create"
        print(f"[dry-run] {action} {path}")
        return action
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    return "written"


def copy_bundle_assets(host_root: Path, force: bool, dry_run: bool) -> dict[str, int]:
    """Deploy bundled .agents/templates/, .agents/hooks*, skill-triggers.json, and JIT scripts into the host repo."""
    deployed = {"templates": 0, "hooks": 0, "scripts": 0}
    tmpl_src = BUNDLES_DIR / "templates"
    if tmpl_src.is_dir():
        for src in sorted(tmpl_src.rglob("*")):
            if src.is_file() and "__pycache__" not in src.parts and src.suffix != ".pyc":
                rel = src.relative_to(tmpl_src)
                dst = host_root / ".agents" / "templates" / rel
                status = write_if_needed(dst, src.read_text(encoding="utf-8"), force=force, dry_run=dry_run)
                if status in ("written", "create", "overwrite"):
                    deployed["templates"] += 1

    hooks_json = BUNDLES_DIR / "hooks.json"
    if hooks_json.is_file():
        status = write_if_needed(
            host_root / ".agents" / "hooks.json",
            hooks_json.read_text(encoding="utf-8"),
            force=force,
            dry_run=dry_run,
        )
        if status in ("written", "create", "overwrite"):
            deployed["hooks"] += 1

    hooks_src = BUNDLES_DIR / "hooks"
    if hooks_src.is_dir():
        for src in sorted(hooks_src.rglob("*")):
            if src.is_file() and "__pycache__" not in src.parts and src.suffix != ".pyc":
                rel = src.relative_to(hooks_src)
                dst = host_root / ".agents" / "hooks" / rel
                status = write_if_needed(dst, src.read_text(encoding="utf-8"), force=force, dry_run=dry_run)
                if status in ("written", "create", "overwrite"):
                    deployed["hooks"] += 1

    for rel_src, rel_dst in (
        (Path("skills") / "skill-triggers.json", Path(".agents") / "skills" / "skill-triggers.json"),
        (Path("skills") / "external-skills-registry.json", Path(".agents") / "skills" / "external-skills-registry.json"),
        (Path("domain-scopes.json"), Path(".agents") / "domain-scopes.json"),
    ):
        src_p = BUNDLES_DIR / rel_src
        if src_p.is_file():
            status = write_if_needed(host_root / rel_dst, src_p.read_text(encoding="utf-8"), force=force, dry_run=dry_run)
            if status in ("written", "create", "overwrite"):
                deployed["scripts"] += 1

    scripts_src = BUNDLES_DIR / "scripts"
    if scripts_src.is_dir():
        for src in sorted(scripts_src.rglob("*")):
            if src.is_file() and "__pycache__" not in src.parts and src.suffix != ".pyc":
                rel = src.relative_to(scripts_src)
                dst = host_root / "scripts" / rel
                status = write_if_needed(dst, src.read_text(encoding="utf-8"), force=force, dry_run=dry_run)
                if status in ("written", "create", "overwrite"):
                    deployed["scripts"] += 1

    return deployed


def ensure_gitignore(host_root: Path, dry_run: bool) -> str:
    gitignore = host_root / ".gitignore"
    entries = ("logs/*.log", "task-tracker/")
    if gitignore.is_file():
        existing = gitignore.read_text(encoding="utf-8", errors="ignore")
        lines = {line.strip() for line in existing.splitlines()}
        missing = [e for e in entries if e not in lines]
        if not missing:
            return "kept"
        addition = "\n".join(missing)
        new_content = existing.rstrip("\r\n") + f"\n\n# Agentic-SDD-Vibe local runtime & task-tracker\n{addition}\n"
    else:
        new_content = "# Agentic-SDD-Vibe local runtime & task-tracker\nlogs/*.log\ntask-tracker/\n"

    if dry_run:
        print(f"[dry-run] update {gitignore} (+ {', '.join(entries)})")
        return "dry-run"
    gitignore.write_text(new_content.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    return "updated"


def _package_json_deps(host_root: Path) -> set[str]:
    pkg = host_root / "package.json"
    if not pkg.is_file():
        return set()
    try:
        data = json.loads(pkg.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return set()
    deps: set[str] = set()
    for section in ("dependencies", "devDependencies", "peerDependencies"):
        block = data.get(section)
        if isinstance(block, dict):
            deps.update(str(k).lower() for k in block.keys())
    return deps


def generate_runtime_configs(
    host_root: Path,
    dry_run: bool = False,
    install_precommit: bool = False,
    with_runtime_configs: bool = False,
) -> list[str]:
    """Create Prettier / ESLint / pre-commit configs at runtime ONLY when declared or explicitly opted in."""
    created: list[str] = []
    deps = _package_json_deps(host_root)
    if with_runtime_configs or "prettier" in deps:
        prettierrc = host_root / ".prettierrc"
        if not prettierrc.exists():
            write_if_needed(
                prettierrc,
                json.dumps({"semi": True, "singleQuote": True, "trailingComma": "es5", "printWidth": 100}, indent=2) + "\n",
                force=False,
                dry_run=dry_run,
            )
            created.append(".prettierrc")
        prettierignore = host_root / ".prettierignore"
        if not prettierignore.exists():
            write_if_needed(
                prettierignore,
                "node_modules/\ndist/\nbuild/\n.next/\nlogs/\ntask-tracker/\n",
                force=False,
                dry_run=dry_run,
            )
            created.append(".prettierignore")
    if with_runtime_configs or "eslint" in deps:
        eslintrc = host_root / ".eslintrc.json"
        if not eslintrc.exists():
            write_if_needed(
                eslintrc,
                json.dumps({"env": {"node": True, "es2022": True}, "parserOptions": {"ecmaVersion": 2022}}, indent=2) + "\n",
                force=False,
                dry_run=dry_run,
            )
            created.append(".eslintrc.json")
    if install_precommit:
        precommit = host_root / ".pre-commit-config.yaml"
        if not precommit.exists():
            write_if_needed(
                precommit,
                "repos:\n  - repo: local\n    hooks:\n      - id: check-docs\n        name: Docs check\n        entry: python scripts/check_docs.py\n        language: system\n        pass_filenames: false\n",
                force=False,
                dry_run=dry_run,
            )
            created.append(".pre-commit-config.yaml")
    return created


def run_activation_jit(host_root: Path, mode: str, dry_run: bool = False) -> dict[str, object]:
    """Activate JIT skill resolution and model/effort routing baseline during activation."""
    if dry_run:
        return {"jit_activated": True, "dry_run": True}
    scripts_dir = str(host_root / "scripts")
    if (host_root / "scripts" / "resolve_skills.py").is_file() and scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    jit_info: dict[str, object] = {"jit_activated": True}
    try:
        from resolve_skills import resolve_skills  # type: ignore[import-not-found]
        resolved = resolve_skills(phase="phase-0-intake", track=mode.upper(), auto_detect=True, project_root=host_root)
        jit_info["phase_0_skills"] = [s["name"] for s in resolved.get("active", [])]
    except Exception:
        jit_info["phase_0_skills"] = []
    return jit_info


def activate(
    host_root: Path,
    mode: str = "auto",
    ides: str = "auto",
    domain: str | None = None,
    force: bool = False,
    dry_run: bool = False,
    no_prune: bool = False,
    install_precommit: bool = False,
    with_runtime_configs: bool = False,
) -> dict[str, object]:
    manifest = sync_ide.load_bundle_manifest()
    resolved_mode = detect_mode(host_root) if mode == "auto" else mode
    if resolved_mode not in manifest:
        raise ValueError(f"Unsupported mode '{resolved_mode}'. Use: auto, vibe, sdlc, adlc")

    commands_count = len(manifest[resolved_mode]["commands"])
    skills_count = len(manifest[resolved_mode]["skills"])
    activated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        skill_rel_path = SKILL_DIR.resolve().relative_to(host_root.resolve()).as_posix()
    except ValueError:
        skill_rel_path = ".agents/skills/ca-skills-guide"

    ctx = {
        "MODE": resolved_mode,
        "MODE_UPPER": resolved_mode.upper(),
        "COMMANDS_COUNT": str(commands_count),
        "ACTIVATED_AT": activated_at,
        "SKILL_REL_PATH": skill_rel_path,
    }

    actions: dict[str, object] = {
        "mode": resolved_mode,
        "commands_count": commands_count,
        "skills_count": skills_count,
    }
    actions["logs_gitkeep"] = write_if_needed(host_root / "logs" / ".gitkeep", "", force=False, dry_run=dry_run)
    actions["gitignore"] = ensure_gitignore(host_root, dry_run=dry_run)
    actions["AGENTS.md"] = write_if_needed(
        host_root / "AGENTS.md", render_template("AGENTS.md.tmpl", ctx), force=force, dry_run=dry_run
    )
    actions["docs/plan.md"] = write_if_needed(
        host_root / "docs" / "plan.md", render_template("docs-plan.md.tmpl", ctx), force=force, dry_run=dry_run
    )

    if resolved_mode in ("sdlc", "adlc"):
        actions["docs/spec.md"] = write_if_needed(
            host_root / "docs" / "spec.md", render_template("docs-spec.md.tmpl", ctx), force=force, dry_run=dry_run
        )
        actions["docs/features/FEAT-001-example.md"] = write_if_needed(
            host_root / "docs" / "features" / "FEAT-001-example.md",
            render_template("feature-spec.md.tmpl", ctx),
            force=force,
            dry_run=dry_run,
        )

    actions["bundle_assets"] = copy_bundle_assets(host_root, force=force, dry_run=dry_run)
    actions["runtime_configs"] = generate_runtime_configs(
        host_root,
        dry_run=dry_run,
        install_precommit=install_precommit,
        with_runtime_configs=with_runtime_configs,
    )
    jit_info = run_activation_jit(host_root, resolved_mode, dry_run=dry_run)
    actions["jit"] = jit_info

    is_monorepo = sync_ide.is_source_monorepo(host_root)
    state_payload: dict[str, object] = {
        "framework": "agentic-sdd-vibe",
        "project_type": "monorepo" if is_monorepo else "universal",
        "mode": resolved_mode,
        "commands_count": commands_count,
        "skills_count": skills_count,
        "skill_path": skill_rel_path,
        "jit_activated": True,
        "activated_at": activated_at,
    }
    if domain:
        state_payload["domain"] = domain.strip().lower()
    actions["state_file"] = write_if_needed(
        host_root / ".adlc-sdlc-vibe.json",
        json.dumps(state_payload, indent=2) + "\n",
        force=True,
        dry_run=dry_run,
    )
    actions["ide_sync"] = sync_ide.sync(host_root, mode=resolved_mode, ides_arg=ides, dry_run=dry_run)
    ides_lower = ides.strip().lower()
    if not is_monorepo and not no_prune and ides_lower not in ("all", "none"):
        selected_ides = sync_ide.resolve_ides(host_root, ides)
        actions["pruned"] = sync_ide.prune_unused_ides(host_root, selected_ides, dry_run=dry_run)
    else:
        actions["pruned"] = []
    return actions


def detect_grill_me_installed(host_root: Path, home_dir: Path | None = None) -> bool:
    """Return True if grill-me / grilling skill is installed in workspace or user IDE config."""
    home = home_dir if home_dir is not None else Path.home()
    candidates = [
        host_root / ".agents" / "skills" / "grill-me" / "SKILL.md",
        host_root / ".claude" / "skills" / "grill-me" / "SKILL.md",
        home / ".agents" / "skills" / "grill-me" / "SKILL.md",
        home / ".claude" / "skills" / "grill-me" / "SKILL.md",
        home / ".gemini" / "config" / "plugins" / "mattpocock-skills" / "skills" / "grilling" / "SKILL.md",
    ]
    return any(p.is_file() for p in candidates)


def run_wizard() -> tuple[str, str, bool]:
    """Interactive 3-question onboarding wizard returning (mode, ides, minimal)."""
    print("\n=== ca-skills-guide Onboarding Wizard ===")
    print("1. What are you building?")
    print("   [1] Prototype / UI Demo (vibe)")
    print("   [2] Production Web App / SaaS / API (sdlc) [Recommended]")
    print("   [3] AI Agent / RAG / Multi-Team System (adlc)")
    kind = input("Choose [1/2/3] (default: 2): ").strip()
    mode_map = {"1": "vibe", "2": "sdlc", "3": "adlc"}
    mode = mode_map.get(kind, "sdlc")
    ides = input("2. Target IDEs [auto/all/antigravity/claude/cursor/windsurf] (default: auto): ").strip() or "auto"
    profile = input("3. Command profile? [1] Minimal Core (Recommended)  [2] Full Suite (default: 1): ").strip()
    minimal = profile != "2"
    print("=========================================\n")
    return mode, ides, minimal


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Activate ca-skills-guide (Vibe / SDLC / ADLC) in any repository.")
    parser.add_argument("--target", help="Target repository root (auto-detected if omitted)")
    parser.add_argument("--mode", default="auto", choices=["auto", "vibe", "sdlc", "adlc"], help="Framework scope")
    parser.add_argument("--ides", default="auto", help="IDEs to sync: auto, all, none, or comma-separated list")
    parser.add_argument("--domain", help="Project domain scope (e.g., saas-webapp, ecommerce-brand, website-landing, software-app, ai-agents-rag, ml-llm-cv, os-systems)")
    parser.add_argument("--minimal", action="store_true", help="Record minimal onboarding profile in .adlc-sdlc-vibe.json")
    parser.add_argument("--wizard", action="store_true", help="Run interactive 3-question onboarding wizard")
    parser.add_argument("--force", action="store_true", help="Overwrite existing AGENTS.md and starter docs/")
    parser.add_argument("--no-prune", action="store_true", help="Keep unselected IDE adapter folders/files")
    parser.add_argument("--with-runtime-configs", action="store_true", help="Opt-in: generate .prettierrc and .eslintrc.json")
    parser.add_argument("--install-git-hooks", action="store_true", help="Opt-in: generate .pre-commit-config.yaml")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying files")
    args = parser.parse_args(argv)

    if args.wizard:
        args.mode, args.ides, wiz_minimal = run_wizard()
        if wiz_minimal:
            args.minimal = True

    host_root = sync_ide.resolve_host_root(args.target)
    result = activate(
        host_root,
        mode=args.mode,
        ides=args.ides,
        domain=args.domain,
        force=args.force,
        dry_run=args.dry_run,
        no_prune=args.no_prune,
        install_precommit=args.install_git_hooks,
        with_runtime_configs=args.with_runtime_configs,
    )
    print(f"Activated ca-skills-guide in {host_root}")
    print(f"  Mode:     {result['mode']} ({result['commands_count']} commands, {result['skills_count']} skills)")
    print(f"  IDEs:     {result['ide_sync']}")
    if result.get("pruned"):
        print(f"  Pruned:   {', '.join(result['pruned'])}")
    if args.minimal:
        print("  Profile:  minimal (Core loop: /plan-ca-agent -> /run-ca-agent -> /tdd-ca-agent -> /verify-ca-agent -> /release-check-ca-agent)")
    grill_installed = detect_grill_me_installed(host_root)
    if grill_installed:
        print("  grill-me: detected (will trigger during /plan & /plan-ca-agent)")
    else:
        print("  grill-me: not installed -> install: npx skills add mattpocock/skills --skill grill-me")
    print("  JIT Prompt: Understand project topic first, then run /plan-ca-agent or /plan (prompt-builder Option A/B/C)")
    print(f"  Health:   python {SKILL_DIR / 'scripts' / 'doctor.py'} --target \"{host_root}\"")
    print(f"All set! Your codebase is ready ({str(result['mode']).upper()} mode). Start developing with /plan-ca-agent, /plan, or /dashboard-ca-agent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
