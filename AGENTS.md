# Rules for working here

- `README.md` says what belongs in a skill's header. Never put a price, a file format or an exit code of kp in a skill unless a test here holds it to the installed kp.
- Run `python3 tests/test_skills.py` before a commit.
- A skill that needs something new in kp raises `needs-kp`, and kp raises `VERSION` in `src/kp/__init__.py` with it. Until a teammate updates kp, kp keeps their older copy and says so.
