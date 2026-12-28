---
name: kp
description: "The one skill for a project, with the one command `kp`: make or adopt a project, see where it stands, check its decisions (ADRs), write down what changed, log what shipped, draft the announcement, cut a release, keep a note. Use when someone says kp, make a new project, start a project, kp create, set up an analysis, ml, command-line, package or streamlit project, adopt this repo, use kp here, where does this project stand, check my decisions, which decisions still hold, kp changes, what changed, what did we decide, record this decision, write an ADR, log this change, what shipped, update the changelog, draft an announcement, who needs to know, cut a release, keep a note, at the end of a piece of work that chose a library, a tool, a format, a limit or a structure, or when a push is refused because a decision is not checked. For testing kp itself, use kp-from-scratch."
metadata:
  project-types: "all"
  needs-kp: "3"
---

# kp

`kp` does the work, and you notice and write. `kp` alone, in a terminal, opens a menu of all of this and of the person's projects.
Never edit `docs/now.md`, `docs/history.md`, `docs/now/` or the block between `<!-- now: ... -->` and `<!-- /now -->` in a decision. The one exception: when the person says a mark is wrong and asks for it to be corrected, edit only `line`, `rest` or `open` of that answer in `docs/now/`, then run `kp curate --rebuild` and `kp curate` for what it says is due.

| Asked for | Go to |
|---|---|
| A new project | Make |
| A project that exists already | Adopt |
| Where it stands | read `docs/now.md`, then `kp curate --check` |
| Check the decisions | Check the decisions |
| What changed, a decision, are the decisions up to date, the end of a piece of work | What changed, steps 1 to 6 |
| Log what shipped, update the changelog | step 6 |
| An announcement | step 7 |
| A release | step 8 |
| A note: a fact or a lesson that the code does not show | step 9 |

Do one of these per ask. At the end, offer the next one once, such as an announcement after a log line, and stop.

**Do not invent.** Take only what the changes show, the files say or the person said. When you cannot tell what happened, ask.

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

## What changed

### 1. Look

Read `docs/now.md`. Then:

```bash
kp changes
```

It asks no model. It names the commits and files since the decisions were last curated, and the next free number. Read the lines with the `git diff` that it prints, and the new files. If kp has no command `changes`, it is too old: say so, update it with `git pull` in its folder, and begin again.

### 2. Notice

A choice is worth a decision when somebody would have to know it to work here: a dependency, a tool, a format, a place where things live, a limit, a rule, something that was dropped. A bug fix, a rename or more of the same is none. Leave out what `docs/now.md` already says.

**Do not invent.** Take only what the changes show or the person said. When the reason is not known, write "The reason was not recorded". When there is nothing to write down, say so and go to step 4.

### 3. Write

One new file for each decision, `docs/adr/NNN-a-short-title.md`, with the next free number. To change an older decision, write a new one that says what holds now, and leave the older file alone.

There are two kinds. Ask: **would undoing this mean rethinking the project?**

- **No: `kind: choice`.** A tool, a default, a name, a limit. Copy the form in `choice.md`, beside this file: settings such as `tables: pandas`, and one line of why. Run `kp settings` first and take a name that is there; a new name only for a new thing. When it is a rule and no setting, such as "secrets stay out of Git", leave out `sets:` and write one or two sentences under `## Decision`.
- **Yes: `kind: architecture`.** What the project believes, how it is built, what is hard to undo. Copy the form in `architecture.md`, beside this file. It may be as long as it needs. List only options that were really considered, and leave out a section that would be empty.

When you cannot tell, take `choice` and say so. `## Decision` is short and complete in both: `docs/now.md` is made from it, or from the settings. `date` is the day on which it was decided. `changes` has the numbers of the older decisions that this one changes, such as `[6]`: fill it only from what you read in `docs/now.md`, and leave it empty when you know of none. kp checks it all the same.

The status is one word and nothing beside it, because the model does not see what stands there. It is `accepted` only when the person decided it, in this conversation or in words that you can point to. Otherwise it is `proposed`: that it is in the code does not mean that anybody agreed.

### 4. Check

```bash
kp curate --dry-run
```

It says how many requests are due and about what they cost. A proposed decision costs nothing.

- **Nothing due:** run `kp curate`.
- **Something due:** tell the person the number and the price, and wait for their yes. A yes that they already gave for this counts. Then run `kp curate --yes`.
- **It says that somebody wrote by hand in a file:** show the person those lines, put what is a decision in `docs/adr/`, then run `kp curate --set-aside`.
- **It says `No kind given`** in `docs/now.md`: older decisions have none. Do not guess it. Add `kind` only when the person asks for it; that is free.
- **It fails:** say what it said, and that the decision is unchecked. Do not try another way.

### 5. Tell

Read `docs/now.md` again and say in a few plain sentences: what is new, which older decision changed and what is left of it, what stands under `To look at`, what is only proposed and needs their word, and what is not decided. Commit only when they ask, and then what `kp` wrote together with the decision.

### 6. Log

One line in `docs/log.md`, newest last, for each change to what the project uses, runs on or decides, and for each decision of step 3 with its number:

```markdown
- 2026-12-28 — what changed, and why
```

When the file is missing, begin it with `# Log`. In a project that does not ship versions, that line is the whole record.

A project that ships versions, with a `CHANGELOG.md` or version tags, also gets an entry there:

- First compare its newest entries with `git log --oneline -20`. When something that shipped is missing, say so and offer to add it before the new one.
- Put it under `## [Unreleased]`, in `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` or `Security`. One change may go in two.
- Write for the person who did not do the work: what changed for them, with the pull request or commit. Say plainly when people will see something behave differently.
- When it ships versions and has no `CHANGELOG.md`, make one that begins with `# Changelog`, a line that it follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and `## [Unreleased]`.

### 7. Announce

- Ask who needs to know, when nobody said: the team, a wider group of engineers, or people who are not technical. Each gets a draft of its own.
- Take the facts from the decision, `docs/log.md` and the changelog. Do not ask again for what is written.
- In this order: what changed, why it matters to them, what they need to do or that they need to do nothing, and where to ask. As long as the change deserves.
- Save it as `docs/communications/YYYY-MM-DD-short-title.md` and show it, ready to copy. Never send it.

### 8. Release

- When `## [Unreleased]` is empty, say so and stop.
- Propose the next version from what is in it: something that breaks raises the first number, something new the second, fixes alone the third. The number is the person's choice.
- Rename `## [Unreleased]` to `## [1.4.0] - YYYY-MM-DD` with their number, and put a new empty `## [Unreleased]` above it. No tag and no push unless they ask.

### 9. Note

A fact that the code does not show, or a lesson from this project: one short file, `docs/notes/a-short-title.md`, with what it is, the cases it comes from, and what to do about it. Show it first and write it after a yes: a wrong note misleads whoever reads it next. When it is a lesson for every project, say so: it belongs to the team, not to this project.

## Read the result

| Exit | `kp create` | `kp curate` |
|---|---|---|
| 0 | the project is whole | every decision is checked |
| 1 | it cannot be made like this, and nothing was changed | something is unchecked, or nobody said yes |
| 2 | a step failed. Solve what it says and run the same command again | it could not tell: a request failed, or a file needs a person |
