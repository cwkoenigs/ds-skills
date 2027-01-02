"""The script of kp-hide-secrets: what it hides and what it leaves.

    python3 tests/test_hide_secrets.py
"""
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/kp-hide-secrets/scripts/hide.py"
sys.path.insert(0, str(SCRIPT.parent)); sys.dont_write_bytecode = True
import hide  # noqa: E402


class Masks(unittest.TestCase):
    """What a file of settings looks like when it is printed. Each secret here begins with "pw-", and what the question needs stays."""
    def seen(self, text, name="docker-compose.yml"):
        return hide.hide(text, name)

    def test_a_secret_is_hidden_in_every_usual_form(self):
        for text in ('command: ["redis-server", "--requirepass", "pw-a"]', "command: redis-server --requirepass pw-a", "NEO4J_AUTH: neo4j/pw-a", "POSTGRES_PASSWORD: >-\n      pw-a\n      pw-b\n", "  KEY: |\n    pw-a\n\n    pw-b",
                     'run: curl -H "Authorization: Bearer pw-a" https://x', '["--password", "pw-a"]', "  - --password\n  - pw-a", "PASS: pw-a", "DBPASS: pw-a b pw-c", "KEY: pw-a", 'privateKey: "pw-a"', "accessKey=pw-a", "root:pw-a@tcp(db)", "ENV DB_PASSWORD pw-a",
                     "url: postgres://app:pw-a@pw-b@db/app", "url: postgres://app:pw-a/pw-b@db/app", "password = 'pw-a'", '{"token": "pw-a"}', "--token=pw-a", "PASSWORD:pw-a", "test: mysqladmin ping -uroot -ppw-a", 'test: ["CMD", "mysqladmin", "-uroot", "-ppw-a"]', "curl -u me:pw-a https://x", "docker login -u me -p pw-a", '  "--api-key",\n  "pw-a"', "PASSWORD:   pw-a"):
            self.assertNotIn("pw-", self.seen(text), text)
        for token in ("npm_", "AIza", "SG.", "hf_", "whsec_", "re_", "sbp_", "dckr_pat_", "pypi-", "sk-", "ghp_", "https://hooks.slack.com/services/"):
            self.assertNotIn("Abcdef", self.seen(f"See {token}{'Abcdef0123' * 3} here", "README.md"), token)
        self.assertNotIn("pw-", self.seen("export DB_PASSWORD=pw-a", "README.md"))

    def test_what_the_question_needs_stays(self):
        for text, word in (('{"scripts": {"token": "x"}, "dependencies": {"resend": "1"}}', "resend"), ("docker login --password-stdin registry.example.com", "registry.example.com"), ("vercel --token $T deploy && aws s3 ls", "aws s3"),
                           ("uses: docker://alpine@sha256:abc", "alpine"), ("image: postgres:16@sha256:abc", "postgres"), ("https://unpkg.com/react@18", "unpkg.com"), ("uses: actions/create-github-app-token@v2", "create-github-app-token@v2"), ("secrets:\n  resend: x", "resend"), ("- name: Configure AWS credentials\n  uses: aws-actions/x@v4", "aws-actions/x@v4"), ("- name: Set up SSH key\n  uses: webfactory/ssh-agent@v1", "webfactory"),
                           ("secrets:\n  - db_password\nimage: postgres:16", "postgres:16"), ("google-cloud-secret-manager\nstripe", "stripe"), ('"google-cloud-secret-manager",\n"stripe>=5",', "stripe"), ('{"resend": "1", "x": "' + "y" * 60_000, "resend"), ("skeleton-loader-component", "skeleton")):
            self.assertIn(word, self.seen(text), text)

    def test_odd_input_takes_no_time(self):
        start = time.monotonic(); [self.seen((word * 47_000)[:47_000]) for word in ("token", "_key", "a:", "://a:", "pass ", '"', "mysql ", "--key")]; self.assertLess(time.monotonic() - start, 15)

    def test_the_command_prints_a_copy_and_leaves_the_file(self):
        with tempfile.TemporaryDirectory() as top:
            for name, text, stays in (("app.yml", "image: postgres\nPASSWORD: pw-a\n", "postgres"), (".env", "DB_PASSWORD=pw-a\n", "DB_PASSWORD")):
                file = Path(top) / name; file.write_text(text)
                done = subprocess.run([sys.executable, str(SCRIPT), str(file)], capture_output=True, text=True)
                self.assertEqual(done.returncode, 0, done.stderr); self.assertNotIn("pw-", done.stdout); self.assertIn(stays, done.stdout); self.assertEqual(file.read_text(), text)
            self.assertEqual(subprocess.run([sys.executable, str(SCRIPT), f"{top}/none"], capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
