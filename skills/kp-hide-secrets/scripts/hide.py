"""Print a copy of a file without what looks like a secret. The file itself stays as it is.

    python3 hide.py FILE        Markdown: a name such as DB_PASSWORD counts only before "=". A file whose name begins with .env: only its names

It goes by the form of a secret or the name in front of it, so it can miss one and can hide too much. Exit 0, or 2 when the file cannot be read.
"""
import re
import sys
from pathlib import Path

HIDDEN = "[hidden]"
# In every file: a key in a block, a name and password in an address, and a token that shows by its form.
SECRET = ((re.compile(r"-----BEGIN [^-\n]+-----.*?(?:-----END [^-\n]+-----|\Z)", re.S), HIDDEN),
          (re.compile(r"://(?:[^\s\"'<>/:@]*:[^\s\"'<>]*|[^\s\"'<>/:@]+)@(?!sha256:)"), f"://{HIDDEN}@"),
          (re.compile(r"(?<![\w./-])[\w.-]{1,60}:[^\s\"'@/]{1,200}@(?!sha256:)"), f"{HIDDEN}@"),
          (re.compile(r"(hooks\.slack\.com/)[\w/-]+"), rf"\1{HIDDEN}"),
          (re.compile(r"\b(?:(?:sk|pk|rk|whsec|re|hf|npm|sbp|gh[a-z]|github_pat|dckr_pat)_|(?:sk|glpat|pypi|xox[a-z])-|AIza|AKIA|ASIA|eyJ|SG\.)[\w.-]{16,}"), HIDDEN))
# And what stands after a name such as DB_PASSWORD, "--api-key" or privateKey: in a file of settings in any form, in a document only after "=".
NAME_OF = r"(?:pass(?:w|phrase|\b)|pwd|secret|token|credential|api_?key|[_-]key|key\b|[_-]auth\b|authorization)(?![\w.-]{0,60}-stdin)[\w.-]{0,60}[\"']?"
VALUE = r"\"(?:\\.|[^\"\\])*\"?|'[^']*'?"
NAMED = re.compile(rf"({NAME_OF}(?:[ \t]{{0,20}}(?::[ \t]*(?={VALUE}|.)|[=,][ \t]*)|[ \t]{{1,20}}))(?:{VALUE}|(?<=:)[^\n]+|(?<=:[ \t])[^\n]+|[^\s\"']\S*)", re.I)
SET = re.compile(rf"({NAME_OF}=)(?:{VALUE}|\S+)", re.I)
BLOCK = re.compile(rf"{NAME_OF}[ \t]*:[ \t]*[|>][-+\d]*[ \t]*$", re.I)                   # the value is on the lines below, further in
FLAG = re.compile(rf"^[ \t]*(?:-[ \t]+)?[\"']?--[\w-]{{0,60}}?{NAME_OF},?[ \t]*$", re.I)      # the value is the next item of a list
SHORT = re.compile(r"(\bmysql[^\n]{0,200}?[\"' ]-p|\bdocker login[^\n]{0,200}? -p[ ]*|[\"' ](?:-u|--user)[\"', =]{0,4}[\w.-]{1,60}:)[^\s\"',]+")
VARIABLE = re.compile(r"^[ \t]*(?:#[ \t]*)?(?:export[ \t]+)?([A-Z_][A-Z0-9_]*)[ \t]*=(?!=)", re.M)


def hide(text: str, name: str) -> str:
    """The text without what looks like a secret. The name of the file says how to read it."""
    if name.startswith(".env"):
        return "\n".join(VARIABLE.findall(text))
    for pattern, instead in SECRET:
        text = pattern.sub(instead, text)
    return SET.sub(rf"\1{HIDDEN}", text) if name.lower().endswith(".md") else masked(text)


def masked(text: str) -> str:
    """A file of settings without the values of what its name calls a secret, also when the value is on the lines below."""
    out, below, following = [], None, False
    for line in text.split("\n"):
        indent = len(line) - len(line.lstrip())
        if following or below is not None and (not line.strip() or indent > below):
            out.append(f"{line[:indent]}{HIDDEN}" if line.strip() else ""); following = False
            continue
        below = None
        if BLOCK.search(line):
            below = indent
        elif FLAG.search(line):
            following = True
        else:
            line = NAMED.sub(rf"\1{HIDDEN}", SHORT.sub(rf"\1{HIDDEN}", line))
        out.append(line)
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) == 2 else 2)
    try:
        print(hide(Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace"), Path(sys.argv[1]).name))
    except OSError as bad:
        print(f"Not read: {bad}", file=sys.stderr)
        sys.exit(2)
