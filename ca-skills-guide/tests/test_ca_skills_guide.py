"""Self-contained unit tests for ca-skills-guide portable scripts (stdlib only)."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import ModuleType

TESTS_DIR = Path(__file__).resolve().parent
SKILL_DIR = TESTS_DIR.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))


def _load_script(name: str) -> ModuleType:
    path = SCRIPTS_DIR / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load script module {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


sync_ide = _load_script("sync_ide")
activate = _load_script("activate")
doctor = _load_script("doctor")


class TestCaSkillsGuide(unittest.TestCase):
    def test_doctor_self_only_passes(self) -> None:
        rc = doctor.run_doctor(self_only=True, strict=True)
        self.assertEqual(rc, 0)

    def test_activate_greenfield_vibe_sdlc_adlc(self) -> None:
        expected = {"vibe": (9, 13), "sdlc": (17, 20), "adlc": (32, 24)}
        for mode, (cmd_count, skill_count) in expected.items():
            with self.subTest(mode=mode):
                with tempfile.TemporaryDirectory() as tmp:
                    root = Path(tmp)
                    res = activate.activate(root, mode=mode, ides="antigravity")
                    self.assertEqual(res["mode"], mode)
                    self.assertEqual(res["commands_count"], cmd_count)
                    self.assertEqual(res["skills_count"], skill_count)
                    self.assertTrue((root / "logs" / ".gitkeep").is_file())
                    self.assertIn("logs/*.log", (root / ".gitignore").read_text(encoding="utf-8"))
                    self.assertTrue((root / "AGENTS.md").is_file())
                    self.assertTrue((root / "docs" / "plan.md").is_file())
                    self.assertTrue((root / ".agents" / "hooks.json").is_file())
                    self.assertTrue((root / ".agents" / "templates" / "DEVELOPER-INTENT-BRIEF.md").is_file())
                    if mode in ("sdlc", "adlc"):
                        self.assertTrue((root / "docs" / "spec.md").is_file())
                        self.assertTrue((root / "docs" / "features" / "FEAT-001-example.md").is_file())
                    else:
                        self.assertFalse((root / "docs" / "spec.md").exists())

                    workflows = list((root / ".agents" / "workflows").glob("*-ca-agent.md"))
                    self.assertEqual(len(workflows), cmd_count)
                    skills = [d for d in (root / ".agents" / "skills").iterdir() if d.is_dir()]
                    self.assertEqual(len(skills), skill_count + 1)  # +1 for ca-skills-guide itself
                    state = json.loads((root / ".sdd-vibe.json").read_text(encoding="utf-8"))
                    self.assertEqual(state["mode"], mode)
                    self.assertEqual(doctor.run_doctor(target=str(root), strict=True), 0)

    def test_activate_brownfield_non_destructive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("# Custom AGENTS\n", encoding="utf-8")
            (root / ".gitignore").write_text("node_modules/\n", encoding="utf-8")

            activate.activate(root, mode="sdlc", ides="antigravity", force=False)
            self.assertEqual((root / "AGENTS.md").read_text(encoding="utf-8"), "# Custom AGENTS\n")
            gi = (root / ".gitignore").read_text(encoding="utf-8")
            self.assertIn("node_modules/", gi)
            self.assertIn("logs/*.log", gi)

    def test_activate_auto_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "requirements.txt").write_text("langgraph==0.2.0\nopenai\n", encoding="utf-8")
            self.assertEqual(activate.detect_mode(root), "adlc")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text('{"devDependencies":{"vitest":"^2.0.0"}}', encoding="utf-8")
            self.assertEqual(activate.detect_mode(root), "sdlc")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "index.html").write_text("<h1>Demo</h1>", encoding="utf-8")
            self.assertEqual(activate.detect_mode(root), "vibe")

    def test_upgrade_vibe_to_sdlc_to_adlc(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            activate.activate(root, mode="vibe", ides="antigravity")
            self.assertEqual(len(list((root / ".agents" / "workflows").glob("*-ca-agent.md"))), 9)

            activate.activate(root, mode="sdlc", ides="antigravity")
            self.assertEqual(len(list((root / ".agents" / "workflows").glob("*-ca-agent.md"))), 17)
            self.assertTrue((root / "docs" / "spec.md").is_file())

            activate.activate(root, mode="adlc", ides="antigravity")
            self.assertEqual(len(list((root / ".agents" / "workflows").glob("*-ca-agent.md"))), 32)
            self.assertEqual(doctor.run_doctor(target=str(root), strict=True), 0)

    def test_dry_run_writes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            activate.activate(root, mode="sdlc", ides="all", dry_run=True)
            self.assertEqual(list(root.iterdir()), [])

    def test_sync_ide_all_targets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            counts = sync_ide.sync(root, mode="sdlc", ides_arg="all")
            self.assertEqual(counts["antigravity"], {"commands": 17, "skills": 21})
            self.assertEqual(counts["claude"], {"commands": 17, "skills": 21})
            self.assertEqual(counts["cursor"], {"commands": 17, "skills": 0})
            self.assertEqual(counts["windsurf"], {"commands": 17, "skills": 0})
            self.assertEqual(counts["codex"], {"commands": 0, "skills": 21})
            self.assertEqual(counts["copilot"], {"commands": 17, "skills": 0})
            self.assertTrue((root / ".claude" / "skills" / "ca-skills-guide" / "SKILL.md").is_file())
            self.assertTrue((root / ".claude" / "skills" / "tdd-enforcer" / "SKILL.md").is_file())
            self.assertTrue((root / ".codex" / "skills" / "ca-skills-guide" / "SKILL.md").is_file())
            self.assertTrue((root / ".github" / "prompts" / "plan-ca-agent.prompt.md").is_file())


if __name__ == "__main__":
    unittest.main()
