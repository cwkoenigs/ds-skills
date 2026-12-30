---
name: kp
description: "The one skill for a project, with the one command `kp`: make a project, see where it stands, say what is decided now (ADRs), write down what changed, log what shipped, draft the announcement, cut a release, keep a note. Use when someone says kp, make a new project, start a project, kp create, set up an analysis, ml, command-line, package or streamlit project, adopt this repo, use kp here, where does this project stand, check my decisions, which decisions still hold, kp changes, what changed, what did we decide, record this decision, write an ADR, log this change, what shipped, update the changelog, draft an announcement, who needs to know, cut a release, keep a note, at the end of a piece of work that chose a library, a tool, a format, a limit or a structure, or when a push is refused because docs/now.md is behind. For testing kp itself, use kp-from-scratch."
metadata:
  project-types: "all"
  needs-kp: "5"
---

# kp

`kp create` makes a project. Everything else here is you reading and writing plain files: no command calls a model, and nothing is kept but the files. The one guard: a push is refused while `docs/now.md` is behind `docs/adr/`.

| Asked for | Go to |
|---|---|
| A new project | Make |
| A project that exists already, adopt this repo, use kp here | Make, the last paragraph, then Now |
| Where it stands, what is decided now, are the decisions up to date, a push refused because `docs/now.md` is behind | Now |
| What changed, a decision, the end of a piece of work | What changed, steps 1 to 3 |
| Log what shipped, update the changelog | step 4 |
| An announcement | step 5 |
| A release | step 6 |
| A note: a fact or a lesson that the code does not show | step 7 |

Do one of these per ask. At the end, offer the next one once, such as an announcement after a log line, and stop.

**Do not invent.** Take only what the changes show, the files say or the person said. When you cannot tell what happened, ask.

## Make

```bash
kp create ~/dev/my-tool --type python-cli
```

Types: `base`, `analysis`, `ml`, `python-cli`, `python-package`, `streamlit-app`. It makes the files, a first `docs/now.md`, the environment, a local repository and the check before a push. It asks no model and pushes nothing. **Run again, it finishes what is missing and rewrites nothing.**

A repository made some other way: in it, `kp guidance --restore`. It adds only kp's parts, the rules at the end of `AGENTS.md`, a pointer for Copilot when there is none and the check before a push, and turns the check on in this clone. Show the person what it printed, then do Now, since a push is refused until `docs/now.md` is there.

## Now

Read every file in `docs/adr/`, whole, oldest first: a later decision wins over an earlier one where they disagree, also when it does not say so. Then write `docs/now.md` again from nothing:

```markdown
# What is decided now

Rewritten whole from docs/adr up to ADR 063 on 2026-12-28. The files there are the record; this page is only a summary of them.

## Topic

- What holds, in one line, with its limits and conditions. (012, partly 004)

## Not decided

- A question that a later decision opened and none settled. (019)

## Only proposed

- 021 What it proposes.
```

- The first line says the highest number in `docs/adr/`, as `up to ADR 063`: the check before a push compares it with the newest file, and refuses the push while it is lower.
- One line for each thing that holds, under a topic. The numbers say where it comes from; when a later file changed part of an older one, say `partly`.
- A decision that a later one replaced entirely gets no line.
- Write only what the files say. When two files disagree and neither is clearly later, put the question under `Not decided`.

Then `git diff docs/now.md` shows what changed since the last time: tell the person that, in a few plain sentences. Commit only when they ask.

## What changed

### 1. Look

`git log` and `git diff` since `docs/now.md` was last committed. Read the new files too.

### 2. Write

A choice is worth a decision when somebody would have to know it to work here: a dependency, a tool, a format, a place where things live, a limit, a rule, something that was dropped. A bug fix, a rename or more of the same is none.

One new file for each, `docs/adr/NNN-a-short-title.md`, with the next free number. To change an older decision, write a new one that says what holds now, and leave the older file alone. Copy the form in `choice.md` (a tool, a default, a name, a limit) or `architecture.md` (how it is built, what is hard to undo), beside this file. When the reason is not known, write "The reason was not recorded".

The status is `accepted` only when the person decided it, in this conversation or in words you can point to. Otherwise it is `proposed`.

### 3. Now

Do Now above, and say what the new decision changed.

### 4. Log

One line in `docs/log.md`, newest last, for each change to what the project uses, runs on or decides, and for each decision of step 2 with its number:

```markdown
- 2026-12-28 — what changed, and why
```

When the file is missing, begin it with `# Log`. In a project that does not ship versions, that line is the whole record.

A project that ships versions, with a `CHANGELOG.md` or version tags, also gets an entry there:

- First compare its newest entries with `git log --oneline -20`. When something that shipped is missing, say so and offer to add it before the new one.
- Put it under `## [Unreleased]`, in `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` or `Security`. One change may go in two.
- Write for the person who did not do the work: what changed for them, with the pull request or commit. Say plainly when people will see something behave differently.
- When it ships versions and has no `CHANGELOG.md`, make one that begins with `# Changelog`, a line that it follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and `## [Unreleased]`.

### 5. Announce

- Ask who needs to know, when nobody said: the team, a wider group of engineers, or people who are not technical. Each gets a draft of its own.
- Take the facts from the decision, `docs/log.md` and the changelog. Do not ask again for what is written.
- In this order: what changed, why it matters to them, what they need to do or that they need to do nothing, and where to ask. As long as the change deserves.
- Save it as `docs/communications/YYYY-MM-DD-short-title.md` and show it, ready to copy. Never send it.

### 6. Release

- When `## [Unreleased]` is empty, say so and stop.
- Propose the next version from what is in it: something that breaks raises the first number, something new the second, fixes alone the third. The number is the person's choice.
- Rename `## [Unreleased]` to `## [1.4.0] - YYYY-MM-DD` with their number, and put a new empty `## [Unreleased]` above it. No tag and no push unless they ask.

### 7. Note

A fact that the code does not show, or a lesson from this project: one short file, `docs/notes/a-short-title.md`, with what it is, the cases it comes from, and what to do about it. Show it first and write it after a yes: a wrong note misleads whoever reads it next. When it is a lesson for every project, say so: it belongs to the team, not to this project.
