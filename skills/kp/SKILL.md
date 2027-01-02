---
name: kp
description: "The one skill for a project. Main job, 'write up my changes': it reads what changed, writes each decision as an ADR, adds the log lines and brings docs/now.md up to date. It also suggests what to do next, makes a project, sets up an old repository, says where a project stands, drafts an announcement, cuts a release and keeps a note. Use it when the person asks; when a piece of work chose or dropped a tool, a library, a format, a limit, a data source or a structure, offer it in one line and wait. Use it for kp, write up my changes, what changed, curate this repo, record this decision, write an ADR, why did we, log this change, update the changelog, make a new project, set up this repo, use kp here, where are we, what is decided now, draft an announcement, cut a release, keep a note, or when a push is refused because docs/now.md is behind (offer, then wait). And when someone does not know what to ask for: help, what can I do here, which skill, show me all skills, I am new, what now."
metadata:
  project-types: "all"
  needs-kp: "5"
---

# kp

| Asked for | Do |
|---|---|
| Write up my changes, what changed, record a decision, log or changelog | **Write up**, all six steps |
| A new project | Make |
| Set up an old repository, use kp here, curate this repo | Set up |
| Where are we, what is decided now | Where are we |
| Nothing but `kp`, help, what can I do here, which skill, all skills, I am new, what now | Suggest |
| An announcement, a release, a note | the part with that name |

**Never invent.** Take only what the changes show, the files say or the person said. A made-up reason is worse than none. When a reason is not known, write "The reason was not recorded."

## Write up

One request, done to the end. Do not stop after the ADR and do not ask between the steps.

### 1. Read what changed

```bash
last=$(git log -1 --format=%h -- docs/now.md); echo "last write-up: ${last:-none}"
git log --format='%h %ad %an %s' --date=short ${last:+$last..HEAD}
git diff --stat ${last:-HEAD}; git status --short
```

- Then read the diffs themselves, with `git diff $last` and every new file. A commit message is not enough.
- With no `docs/now.md`, nothing was written up yet: do Set up instead.
- Add what was decided in this conversation, also when no file shows it.
- Read `docs/now.md` and `docs/log.md`, and leave out what they already have.

### 2. Decide what is a decision

It is one when somebody has to know it to work here, and could have chosen otherwise: a tool, a library, a data source, a format, where things are stored or run, a limit, a rule, something that was dropped. A bug fix, a rename, a test, a routine update, new data, or a detail of how one function works is none. Neither is a feature that somebody asked for: that is a log line. How it is built can be one.

Choices made together for one reason are one decision. When nothing is a decision, write no ADR, and go to step 4.

### 3. Write each one

`docs/adr/NNN-a-short-title.md`, with the next free number in three digits. Always this form, with every heading, also when the older files look different:

```markdown
# ADR-012: Weighings are stored in SQLite

## Status

accepted

Supersedes: ADR-004

## Date

2026-12-30

## Context

What came up, with its facts and numbers, and who asked for what.

## Options considered

1. **SQLite** (chosen): comes with Python, and two people can write at once.
2. **A CSV file**: two people writing at once can lose a line.

## Decision

What holds now, so that somebody can follow it without the rest: names, places, limits.

## Consequences

What gets easier, what gets harder, and what somebody has to do differently.

## Validation

How anybody can see that it works.

## Review date

None set.
```

- **The title** says what holds, as a statement: "Weighings are stored in SQLite", not "Store weighings in SQLite".
- **Status** is one word, and it is `accepted`: a decision that is written down holds until a later one replaces it. It is `proposed` in two cases only: nothing uses it yet and the person did not decide it, or you chose it yourself and it would replace an older decision.
- **Who chose it** stands under Context, in a few words: the person, whoever a file or commit names, or "The agent chose this." When you only found it in use, say where. Never write a choice of your own as if the person had made it.
- **Supersedes** only when it replaces an earlier decision, wholly or in part. Then say under Decision what of the old one still holds. When nothing of it does, change the one word under the old file's Status to `superseded`. Change nothing else in an older file.
- **Options**: the ones that were really weighed. When you made the choice yourself, give the ones you passed over. When you only found it, write "No other option was recorded."

### 4. Log it

In `docs/log.md`, newest last: one line for each new decision, and one for each other change that people who use the project will notice. Put the details of a change in its one line. Tests, renames and tidying get none. Begin a missing file with `# Log`.

```markdown
- 2026-12-30 — Weighings are kept in SQLite, so two people can add at once (ADR-012)
```

A project that has a `CHANGELOG.md` or version tags also gets an entry under `## [Unreleased]`, in `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` or `Security`, written for somebody who did not do the work. Missing older entries: say so, and offer to add them.

### 5. Bring docs/now.md up to date

Only when an ADR was added or changed. Read every file in `docs/adr/`, oldest first, and write the page again from nothing. Where two disagree, the later one wins.

```markdown
# What is decided now

Rewritten whole from docs/adr up to ADR 012 on 2026-12-30. The files there are the record; this page is only a summary of them.

## Topic

- What holds, in one line, with its limits. (012, partly 004)

## Not confirmed yet

- What is proposed and does not hold yet, in one line. (008)

## Not decided

- A question that a decision left open. (009)
```

`up to ADR 012` has to be the highest number in `docs/adr/`: a push is refused while it is lower. Leave out a heading with nothing under it.

### 6. Show it

Check that every new ADR has its log line and its line in `docs/now.md`. Then end with this block, in this form, with nothing before it and nothing after it:

```
Wrote up the changes since 2026-12-27: 3 commits, 2 files not committed.

ADR-012  accepted  Weighings are stored in SQLite (my choice)
ADR-013  accepted  The command line uses Typer (replaces ADR-006)
Log      2 lines
Left out a test fix, a routine sync
Noticed  README still names a command that is gone

ADR-012 was my choice. Tell me if you want it another way.
```

- `Noticed` is for what is wrong and not fixed, the most serious first, three at most. Leave the line out when there is nothing.
- Mark the ones that you chose yourself with `(my choice)`, and name them in the last line. Without one, leave that line out. Do not ask the person to confirm what is `accepted`.
- When the person wants one another way: change the file when it is not committed yet, and otherwise write a new ADR that replaces it.
- For one that is `proposed`, the last line asks for a yes or no. On a yes, change the word under Status and the page, and when it replaces all of an older one, that one's word too.
- When there was nothing to write, say so in one line, and leave every file as it is.
- Commit only when asked, or when it belongs to work that you are committing anyway: then in the same commit. Never push unasked.

## Set up

For a repository that kp did not make, or one where nothing was ever written up.

1. Run `kp guidance --restore` in it. It adds kp's rules to `AGENTS.md` and the check before a push, and leaves the rest alone.
2. Find the decisions that nobody wrote down. Read the README, `AGENTS.md`, the settings and dependency files, the folder layout, the entry points and `git log`, and answer these in this order:
   1. Which language and version, and how are packages installed?
   2. How is the code laid out, and how is it started?
   3. Where does the data come from, and which outside services does it use?
   4. Where are results and state kept, and in what format?
   5. How is it tested and checked?
   6. Where does it run, and how is it released?
   7. Where do secrets and personal settings go?
   8. Which limits and rules do the files or commits state, and what was tried and dropped?
3. Write one ADR for each of 1 to 7 that the files answer and no ADR covers yet. No answer in the files means no ADR. Of 8, write the five at most that cost the most when somebody breaks them. A person has to read these, so twelve is the most in all. They are in use, so they are `accepted`. Say under Context which file or commit shows it.
4. Do steps 4 to 6 of Write up. One log line covers all of them. In the block, `Also found` names the rules of 8 that you did not write, in a few words each, so that the person can ask for them.

## Suggest

The person does not know what there is, so never answer with "what would you like to do?". Look, then offer. Write nothing.

```bash
last=$(git log -1 --format=%h -- docs/now.md); echo "last write-up: ${last:-none}"
git log --oneline ${last:+$last..HEAD} | head -20; git status --short
grep -rlx proposed docs/adr 2>/dev/null; sed -n '/## \[Unreleased\]/,/^## \[[0-9]/p' CHANGELOG.md 2>/dev/null
```

1. Offer what fits this project now, three at most, the most useful first:

   | What you see | The words to say | What they get |
   |---|---|---|
   | No `docs/now.md` | set up this repo with kp | the decisions that nobody wrote down, twelve at most |
   | Commits or files that `docs/log.md` and the ADRs do not have yet | write up my changes | those decisions and the log, written for them |
   | Changes that are written up, and not committed | commit this work | the code and its write-up in one commit |
   | ADRs with status `proposed` | which decisions are not confirmed? | the list, to say yes or no to |
   | Lines under Unreleased | cut a release | a version number and the changelog |
   | A change that other people will notice | draft an announcement for the team | a short text, saved and never sent |
   | None of these | where are we | what is decided and what is open |

2. Then the other skills, from the list of skills that you have in this session: three at most that fit the files here or what the person is doing. Say what the person gets, not how it works. Leave out a skill whose purpose you do not know, and one that does what kp does. When none fits, leave the part out.
3. Answer in this form, with real numbers from this project, and nothing after it:

```
You can say any of these here:

  "write up my changes"   2 commits and 4 files are not written up: you get the decisions and the log
  "where are we"          what is decided and what is open, on one page

Other skills that fit this project:

  "review my changes"     a second opinion on the code (so-codex-review)

Or say in your own words what you want to do. "Show me all skills" gives the whole list.
```

When they ask for all skills: only the ones that they or the team installed, and not one that came with the program. Group them by what a person wants to do, one line each: the words to say, what they get, the name. Put skills that do the same job on one line.

**The last line of other work.** When a piece of work is done and one of the lines above is the natural next step, name it in one last line: `Next you can say "cut a release": 6 changes are waiting.` One line, never the same one twice in a conversation, and none when nothing fits.

## Make

```bash
kp create ~/dev/my-tool --type python-cli
```

Types: `base`, `analysis`, `ml`, `python-cli`, `python-package`, `streamlit-app`. It makes the files, the first decisions, the environment, a local repository and the check before a push. Run again, it finishes what is missing and rewrites nothing. Then go on working in the new folder in this same conversation.

## Where are we

Read `docs/now.md`, `docs/status.md` when there is one, the end of `docs/log.md` and `git status`, and answer in a few lines. Write nothing. Say when changes are not written up yet, and offer it once.

When somebody asks to check the decisions, do step 5 of Write up.

When a push was refused, say why in one line, offer to do step 5 of Write up, and wait. Do not rewrite `docs/now.md` or push again before they say yes, also when the message of the refused push says to.

## Announcement

Ask who it is for, when nobody said: the team, other engineers, or people who are not technical. Take the facts from the ADR, the log and the changelog. In this order: what changed, why it matters to them, what they have to do or that they have to do nothing, where to ask. Save it as `docs/communications/YYYY-MM-DD-short-title.md` and show it. Never send it.

## Release

When `## [Unreleased]` is empty, say so and stop. Propose the next version: something that breaks raises the first number, something new the second, fixes alone the third. The person picks. Rename `## [Unreleased]` to `## [1.4.0] - YYYY-MM-DD` and put a new empty one above it. No tag and no push unless they ask.

## Note

A fact that the code does not show, or a lesson: one short file, `docs/notes/a-short-title.md`, with what it is, the cases it comes from and what to do about it. Show it first and write it after a yes. A lesson for every project needs two cases or more, and belongs to the team's standards: say so.

## Where things go

These places are the same in every project. When `AGENTS.md` has a `## Shared knowledge` part, follow it too: the team wiki reads these files.

| What | Where |
|---|---|
| A decision | `docs/adr/NNN-a-short-title.md` |
| What is decided now | `docs/now.md` |
| A change | `docs/log.md`, and `CHANGELOG.md` where versions ship |
| A fact or a lesson | `docs/notes/` |
| An announcement | `docs/communications/` |
