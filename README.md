# ds-skills

The skills for agents that go with `kp`. **Nobody installs this folder.** `kp` fetches it, links the skills for Claude Code, Codex and Cortex Code, and keeps them up to date: each command looks for a newer commit, at most every 15 minutes.

| Skill | For | What it does |
|---|---|---|
| `kp` | every project | the one skill. "Write up my changes" writes the decisions, the log and `docs/now.md` from what changed; it also makes a project, sets up an old repository, and drafts the announcement, the release and notes |
| `kp-hide-secrets` | every project, optional | only when asked: prints a copy of a file with its passwords, tokens and keys blanked out. It can miss some |

## Add or change one

A skill is a folder in `skills/` with a `SKILL.md`. Its name begins with `kp`. Its header says who it is for and which kp it needs:

```yaml
metadata:
  project-types: "ml, analysis"   # or "all"
  needs-kp: "2"                   # `kp version` says which one you have
```

`kp skills` then lists it in every project of those types, with no change there. Before a commit:

```bash
python3 tests/test_skills.py
python3 tests/test_hide_secrets.py
```

It checks the headers and runs every `kp` command that a skill names against the installed kp, in a made-up project with a stand-in for the model.

**Whoever can push to `main` here changes what everybody's agents do.** Let changes in only after somebody else has read them. Do not rewrite the history of `main`: kp does not follow that.
