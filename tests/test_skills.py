"""The skills against the installed kp: their headers, and every command that they name. No model is called.

    python3 tests/test_skills.py          KP=/path/to/main tests another kp than the one on the PATH
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KP = os.environ.get("KP") or shutil.which("kp")
MODEL = r"""#!/bin/sh
cat > /dev/null
echo call >> "$CALLS"
echo '{"result": "{\"changes\": [], \"answered\": [], \"line\": \"Tea.\"}"}'
"""


class Skills(unittest.TestCase):
    def setUp(self):
        self.assertTrue(KP, "kp is not installed")
        hold = tempfile.TemporaryDirectory(); self.addCleanup(hold.cleanup); self.top = Path(hold.name).resolve()
        (self.top / "bin").mkdir(); model = self.top / "bin/claude"; model.write_text(MODEL); model.chmod(0o755)
        self.env = {**os.environ, "HOME": str(self.top), "PATH": f"{self.top}/bin:{os.environ['PATH']}", "CALLS": str(self.top / "calls"), "KP_AGENT": "claude", "KP_SKILLS_FROM": "",
                    "GIT_CONFIG_GLOBAL": "/dev/null", **{f"GIT_{who}_{what}": "t@example.invalid" for who in ("AUTHOR", "COMMITTER") for what in ("NAME", "EMAIL")}}

    def kp(self, *words, at=None):
        return subprocess.run([KP, *words], cwd=at or self.top, env=self.env, capture_output=True, text=True, stdin=subprocess.DEVNULL)

    def test_kp_would_take_them_over(self):
        done = self.kp("skills", "--check", str(ROOT / "skills")); self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_every_command_that_a_skill_names_runs(self):
        for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = skill.read_text().split("\n---\n", 1)[1]
            named = dict.fromkeys(c.split("#")[0].strip() for c in re.findall(r"^kp [^\n]+$", text, re.M) + re.findall(r"`(kp [a-z][^`\n]*)`", text))
            self.assertTrue(named, skill)
            at = self.top / f"p-{skill.parent.name}"; done = self.kp("create", str(at), "--type", "base", "--no-install"); self.assertEqual(done.returncode, 0, done.stderr)
            (at / "docs/adr/006-tea.md").write_text("---\nstatus: accepted\n---\n\n# 6. Tea\n\n## Decision\n\nTea.\n")
            for command in sorted(named, key=lambda c: "--yes" not in c):                  # after the yes nothing is due, so each ends well
                words = command.split()[1:]
                if words[0] == "create" and len(words) > 1:
                    words = ["create", str(self.top / "made"), *words[2:], "--no-install"]
                where = at
                if words[0] == "adopt":                                                   # adopt is for a project that kp did not make
                    where = self.top / f"plain-{skill.parent.name}"; where.mkdir(exist_ok=True)
                    subprocess.run(["git", "init", "-q"], cwd=where, env=self.env, check=True)
                with self.subTest(skill=skill.parent.name, command=command):
                    done = self.kp(*(words if words != ["create"] else ["create", "--help"]), at=where)
                    self.assertEqual(done.returncode, 1 if words == ["skills"] else 0, done.stdout + done.stderr)      # 1: no copy of the skills in this home folder

    def test_each_form_is_a_decision_of_its_kind(self):
        at = self.top / "p"; self.kp("create", str(at), "--type", "base", "--no-install"); told = (ROOT / "skills/kp-changes/SKILL.md").read_text()
        for number, kind in ((6, "choice"), (7, "architecture")):
            self.assertIn(f"`{kind}.md`", told); text = (ROOT / f"skills/kp-changes/{kind}.md").read_text(); self.assertIn("\n## Decision\n" if kind == "architecture" else "\nsets:\n", text); (at / f"docs/adr/{number:03d}-form.md").write_text(text)
        got = json.loads(self.kp("curate", "--check", "--json", at=at).stdout); self.assertEqual((got["not_read"], got["to_check"]), ([], [])); self.kp("curate", at=at)
        page = (at / "docs/now.md").read_text(); self.assertIn("## Only proposed, not agreed\n\n- 006", page); self.assertNotIn("To look at", page)
        past = (at / "docs/history.md").read_text(); self.assertRegex(past, r"\| 006 \| 2026-12-23 \|.*\| choice \| - \| proposed \|"); self.assertRegex(past, r"\| 007 \| 2026-12-23 \|.*\| architecture \| - \| proposed \|")


if __name__ == "__main__":
    unittest.main()
