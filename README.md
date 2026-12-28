# ds-skills

The skills for agents that go with `kp`. **Nobody installs this folder.** `kp` fetches it, links the skills for Claude Code, Codex and Cortex Code, and keeps them up to date: each command looks for a newer commit, at most every 15 minutes.

| Skill | For | What it does |
|---|---|---|
| `kp` | every project | makes or adopts a project, says where it stands and keeps its decisions true |
| `kp-changes` | every project | everything about what changed: the decisions nobody wrote down, checked after a yes, the log or changelog line, the announcement, the release and notes |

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
```

It checks the headers and runs every `kp` command that a skill names against the installed kp, in a made-up project with a stand-in for the model.

**Whoever can push to `main` here changes what everybody's agents do.** Let changes in only after somebody else has read them. Do not rewrite the history of `main`: kp does not follow that.
