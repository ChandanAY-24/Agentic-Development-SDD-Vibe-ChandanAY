#!/usr/bin/env python3
"""Verify shared tooling and dashboard files stay identical across all 3 frameworks."""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FRAMEWORKS = {
    "vibe-code-framework": ROOT / "vibe-code-framework",
    "sdlc-framework": ROOT / "sdlc-framework",
    "adlc-framework": ROOT / "adlc-framework",
}

SHARED_SCRIPTS = [
    "build_plugin.py",
    "check_aeo.py",
    "check_bla.py",
    "check_reasoning.py",
    "embed_3d_diagrams.py",
    "generate_3d_diagrams.py",
    "log_telemetry.py",
    "manifest.py",
    "resolve_skills.py",
    "route_model.py",
    "run-tests.js",
    "sync_ide_adapters.py",
    "task_tracker.py",
]

DASHBOARD_IGNORE = {"node_modules", "dist", ".dashboard-state.json", "local-dashboard-logs", ".env", ".env.local"}
DASHBOARD_IGNORE_SUFFIXES = {".db", ".db-shm", ".db-wal", ".sqlite", ".log"}

# Files in project-dashboard that intentionally carry framework-specific branding/logic
FRAMEWORK_SPECIFIC_DASHBOARD_FILES = {
    "GEMINI.md",
    "README.md",
    "RUN_GUIDE.md",
    "backend/.env.example",
    "backend/package-lock.json",
    "backend/src/server.ts",
    "backend/src/services/agentBridge.ts",
    "backend/src/services/chatOrchestrator.ts",
    "backend/src/services/workspaceScanner.ts",
    "backend/src/services/workspaceSync.ts",
    "backend/tests/api.test.ts",
    "docs/architecture/HLD.md",
    "docs/features/001-project-dashboard.md",
    "frontend/index.html",
    "frontend/package.json",
    "frontend/src/components/layout/AppShell.tsx",
    "frontend/src/pages/HomePage.tsx",
    "frontend/src/pages/ProjectsPage.tsx",
    "frontend/src/pages/SettingsPage.tsx",
    "frontend/src/pages/SignInPage.tsx",
    "frontend/vite.config.ts",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect_dashboard_files(base: Path) -> dict[str, Path]:
    dash = base / "project-dashboard"
    files: dict[str, Path] = {}
    for p in dash.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(dash)
        if any(part in DASHBOARD_IGNORE for part in rel.parts):
            continue
        if any(p.name.endswith(s) for s in DASHBOARD_IGNORE_SUFFIXES):
            continue
        rel_posix = rel.as_posix()
        if rel_posix in FRAMEWORK_SPECIFIC_DASHBOARD_FILES:
            continue
        files[rel_posix] = p
    return files


def main() -> int:
    mismatches: list[str] = []
    names = list(FRAMEWORKS.keys())
    ref_name = "sdlc-framework"
    ref_root = FRAMEWORKS[ref_name]

    for script in SHARED_SCRIPTS:
        ref_file = ref_root / "scripts" / script
        if not ref_file.exists():
            mismatches.append(f"Missing shared script in {ref_name}: scripts/{script}")
            continue
        ref_hash = sha256(ref_file)
        for name, root in FRAMEWORKS.items():
            if name == ref_name:
                continue
            cand = root / "scripts" / script
            if not cand.exists():
                mismatches.append(f"Missing shared script in {name}: scripts/{script}")
            elif sha256(cand) != ref_hash:
                mismatches.append(f"Script drift detected ({ref_name} vs {name}): scripts/{script}")

    dash_maps = {name: collect_dashboard_files(root) for name, root in FRAMEWORKS.items()}
    all_keys = sorted(set().union(*(m.keys() for m in dash_maps.values())))
    for key in all_keys:
        present = {name: m[key] for name, m in dash_maps.items() if key in m}
        if len(present) != len(FRAMEWORKS):
            missing_in = [n for n in names if n not in present]
            mismatches.append(f"Dashboard file missing in {', '.join(missing_in)}: project-dashboard/{key}")
            continue
        hashes = {sha256(p) for p in present.values()}
        if len(hashes) > 1:
            mismatches.append(f"Dashboard drift detected across frameworks: project-dashboard/{key}")

    if mismatches:
        print("check_framework_parity: FAILED")
        for item in mismatches:
            print(f"  - {item}")
        return 1

    print(
        f"check_framework_parity: OK ({len(SHARED_SCRIPTS)} shared scripts, "
        f"{len(all_keys)} shared dashboard files in sync across {len(FRAMEWORKS)} frameworks)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
