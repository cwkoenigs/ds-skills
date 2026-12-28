---
name: kp
description: "Everything about a project with the one command `kp`: make a new one from a template, adopt one that exists, see where it stands, check its decisions (ADRs), and go between projects. Use when someone says make a new project with kp, start a project, kp create, set up an analysis, ml, command-line, package or streamlit project, adopt this repo, use kp here, where does this project stand, check my decisions, curate this project, which decisions still hold, or when a push is refused because a decision is not checked. For what changed, a decision to write, a log line, an announcement or a release, use kp-changes. For testing kp itself, use kp-from-scratch."
metadata:
  project-types: "all"
  needs-kp: "3"
---

# kp

`kp` does the work. Do not make its files or `docs/now.md` by hand. `kp` alone, in a terminal, opens a menu of all of this and of the person's projects.

| Asked for | Do |
|---|---|
| A new project | `kp create ~/dev/my-tool --type python-cli` |
| A project that exists already | `kp adopt`, in its top folder |
| Where it stands | read `docs/now.md`, then `kp curate --check` |
| Check the decisions | `kp curate`, then after a yes `kp curate --yes` |
| What changed, a decision, a log line, an announcement, a release | the skill kp-changes |

## Make

```bash
kp create ~/dev/my-tool --type python-cli
```

Types: `base`, `analysis`, `ml`, `python-cli`, `python-package`, `streamlit-app`. It makes the files, the environment, a local repository
and a check before each push. It asks no model and pushes nothing. **Run again, it finishes what is missing and rewrites nothing.**

## Adopt

```bash
kp adopt --dry-run
```

It lists what it would add: the rules for agents at the end of `AGENTS.md` and `CLAUDE.md`, and the check before a push. Then `kp adopt` adds them.
It only adds, commits nothing and asks no model. When the project has its own hooks, it says so and leaves them; tell the person what it said.

## Check the decisions

```bash
kp curate
```

It says how many requests to a model the new or reworded decisions in `docs/adr/` take and about what they cost, and asks.
Tell the person the number and the price and wait for their yes, then run `kp curate --yes`. It marks the older decisions and writes `docs/now.md`. Commit what it wrote.
`kp curate --check` asks nothing and names what is unchecked.

If curate says that somebody wrote by hand in a file, show the person those lines, put what is a decision in `docs/adr/`, then run `kp curate --set-aside`.
`kp skills` lists what an agent can do in this project, and `kp guidance` shows where its rules for agents differ from what kp writes.

If `kp` is not found, it is not installed on this machine, or `~/.local/bin` is not on the PATH. Ask the person, or their team, where kp is kept.
If curate says that the model program is missing, not signed in or not allowed, tell the person what it said and stop: nothing was checked.

## Read the result

| Exit | `kp create` | `kp curate` |
|---|---|---|
| 0 | the project is whole | every decision is checked |
| 1 | it cannot be made like this, and nothing was changed | something is unchecked, or nobody said yes |
| 2 | a step failed. Solve what it says and run the same command again | it could not tell: a request failed, or a file needs a person |
