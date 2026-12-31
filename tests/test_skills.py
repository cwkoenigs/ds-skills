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
echo '{"result": "x"}'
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

    def test_the_form_is_in_the_skill_and_kp_writes_its_first_decisions_in_it(self):
        """One form in every project. It is in the skill itself, since an agent may not be allowed to open a file beside it."""
        told = (ROOT / "skills/kp/SKILL.md").read_text(); form = told.split("```markdown\n# ADR-", 1)[1].split("```", 1)[0]
        heads = re.findall(r"^## .+$", form, re.M)
        self.assertEqual(heads, ["## " + h for h in ("Status", "Date", "Context", "Options considered", "Decision", "Consequences", "Validation", "Review date")])
        at = self.top / "p"; self.kp("create", str(at), "--type", "base", "--no-install")
        for file in (at / "docs/adr").glob("*.md"):
            text = file.read_text(); self.assertRegex(text, rf"\A# ADR-{file.name[:3]}: .+\n\n## Status\n\naccepted\n"); self.assertLessEqual(set(re.findall(r"^## .+$", text, re.M)), set(heads))

    def test_a_write_up_is_one_request_done_to_the_end(self):
        told = (ROOT / "skills/kp/SKILL.md").read_text(); part = told.split("\n## Write up\n", 1)[1].split("\n## Set up\n", 1)[0]
        self.assertEqual([h[4] for h in re.findall(r"^### .+$", part, re.M)], list("123456"))
        for place in ("docs/adr/", "docs/log.md", "docs/now.md"):
            self.assertIn(place, part)

    def test_somebody_who_does_not_know_kp_is_told_what_to_say(self):
        """Every suggestion gives words that the skill also answers to, and the description has the words of somebody who asks for help."""
        text = (ROOT / "skills/kp/SKILL.md").read_text(); head, told = text.split("\n---\n", 1); part = told.split("\n## Suggest\n", 1)[1].split("\n## Make\n", 1)[0]
        description = re.search(r'^description: "(.*)"$', head, re.M)[1]; self.assertLessEqual(len(description), 1024)      # agents cut or refuse a longer one
        for words in ("help", "what can I do here", "I am new"):
            self.assertIn(words, description)
        for words in ("write up my changes", "where are we", "cut a release", "draft an announcement", "set up this repo"):
            self.assertIn(words, part); self.assertIn(words, description)


if __name__ == "__main__":
    unittest.main()
