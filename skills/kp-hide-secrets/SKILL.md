---
name: kp-hide-secrets
description: "Optional. Print a copy of a file with its passwords, tokens and keys blanked out, to share or paste somewhere. Use it only when the person asks: hide the secrets, blank out the passwords, redact this file, make this safe to share. Never start it unasked."
metadata:
  project-types: "all"
  needs-kp: "2"
---

# kp-hide-secrets

Only when the person asks. No other skill or command needs it.

Run the script beside this file on each file that they name. `kp skills` prints where this folder is.

```bash
python3 scripts/hide.py docker-compose.yml
```

It prints a copy with `[hidden]` in place of each value, and leaves the file as it is. For a file whose name begins with `.env` it prints only the names.

It guesses, from the form of a value or the name in front of it. It misses some, such as `password:` with its plain value on the next line, and it can hide harmless text. Say so when you hand over the copy, and ask the person to look through it before it leaves the machine.
