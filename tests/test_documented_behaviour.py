"""Documentation must describe what the code does; these tests check it against the code."""

from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
MAPPING = REPO_ROOT / "system_diff_tests" / "mapping"
RUN_EXTERNAL = REPO_ROOT / "system_diff_tests" / "testing" / "run_external.py"
O_TESTS = REPO_ROOT / "system_diff_tests" / "testing" / "o_tests"
READMES = ("README.md", "README_de.md")


def _run(args: list[str], base: Path) -> subprocess.CompletedProcess:
    env = dict(os.environ, ELLMOS_BASE_PATH=str(base), PYTHONIOENCODING="utf-8")
    return subprocess.run(
        [sys.executable, *args], capture_output=True, text=True, encoding="utf-8", env=env, timeout=120
    )


class DocumentedBehaviourTests(unittest.TestCase):
    def test_documented_query_db_commands_run_on_a_fresh_database(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "system_diff_tests" / "mapping").mkdir(parents=True)
            populated = _run([str(MAPPING / "populate_db.py")], Path(tmp))
            self.assertEqual(populated.returncode, 0, populated.stderr)
            for name in READMES:
                text = (REPO_ROOT / name).read_text(encoding="utf-8")
                commands = re.findall(r"^python system_diff_tests/mapping/query_db\.py (.+)$", text, re.M)
                self.assertTrue(commands, f"no query_db example in {name}")
                for command in commands:
                    proc = _run([str(MAPPING / "query_db.py"), *command.split()], Path(tmp))
                    self.assertEqual(proc.returncode, 0, f"{name}: {command}: {proc.stdout}")
                    self.assertNotIn("nicht gefunden", proc.stdout, f"{name}: {command}")

    def test_query_db_rejects_unknown_commands(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run([str(MAPPING / "query_db.py"), "--list-features"], Path(tmp))
        self.assertEqual(proc.returncode, 2)

    def test_run_external_rejects_unknown_profile(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run([str(RUN_EXTERNAL), tmp, "--profile", "MEMORY_FOCUS"], Path(tmp))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("unknown profile", proc.stdout)

    def test_observation_profile_runs_b_tests_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "target"
            target.mkdir()
            (target / "README.md").write_text("# Target\n", encoding="utf-8")
            proc = _run([str(RUN_EXTERNAL), str(target), "--profile", "OBSERVATION"], Path(tmp))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("[B-TESTS]", proc.stdout)
        self.assertNotIn("[O-TESTS]", proc.stdout)

    def test_only_o007_and_o008_execute_target_code(self) -> None:
        """README and SECURITY.md name O007/O008 as the only tests that start target scripts."""
        executing = {
            path.name[:4]
            for path in O_TESTS.glob("O0*.py")
            if "subprocess" in path.read_text(encoding="utf-8")
        }
        self.assertEqual(executing, {"O007", "O008"})

    def test_clone_instructions_enter_the_cloned_directory(self) -> None:
        for name in (*READMES, "CONTRIBUTING.md", "llms.txt"):
            text = (REPO_ROOT / name).read_text(encoding="utf-8")
            pairs = re.findall(r"git clone \S+/([\w.-]+?)\.git\s+cd (\S+)", text)
            self.assertTrue(pairs, f"no clone instruction in {name}")
            for repo, directory in pairs:
                self.assertEqual(repo, directory, name)

    def test_documented_test_count_matches_the_suite(self) -> None:
        suite = unittest.TestLoader().discover(str(REPO_ROOT / "tests"), pattern="test_*.py")
        actual = suite.countTestCases()
        patterns = {
            "README.md": r"Automated_suite-(\d+)_tests|(\d+) automated (?:regression|tests)",
            "README_de.md": r"Automatisierte_Suite-(\d+)_Tests|(\d+) automatisierte (?:Regressions|Tests)",
            "llms.txt": r"(\d+) automated contract/unit tests",
        }
        for name, pattern in patterns.items():
            found = re.findall(pattern, (REPO_ROOT / name).read_text(encoding="utf-8"))
            numbers = {int(n) for hit in found for n in ([hit] if isinstance(hit, str) else hit) if n}
            self.assertEqual(numbers, {actual}, name)

    def test_apache_licensed_helpers_carry_license_and_notice(self) -> None:
        helpers = REPO_ROOT / "system_diff_tests" / "testing" / "playwright"
        self.assertIn("Apache License", (helpers / "LICENSE.txt").read_text(encoding="utf-8"))
        for path in helpers.rglob("*.py"):
            head = path.read_text(encoding="utf-8")[:400]
            self.assertIn("SPDX-License-Identifier: Apache-2.0", head, path.name)
            self.assertIn("Modified", head, path.name)
        self.assertIn("anthropics/skills", (REPO_ROOT / "THIRD_PARTY_LICENSES.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
