---
name: kp-changes
description: "Write down the decisions that this project made and nobody recorded, have them checked, and say what is true now. Use when someone says kp changes, what changed, what did we decide, record this decision, write that down, write an ADR, update the decisions, are the decisions up to date, or at the end of a piece of work that chose a library, a tool, a format, a limit or a structure."
metadata:
  project-types: "all"
  needs-kp: "3"
---

# kp-changes

You notice, and `kp` keeps the record. Never edit `docs/now.md`, `docs/history.md`, `docs/now/` or the block between `<!-- now: ... -->` and `<!-- /now -->` in a decision.

## 1. Look

Read `docs/now.md`. Then:

```bash
kp changes
```

It asks no model. It names the commits and files since the decisions were last curated, and the next free number. Read the lines with the `git diff` that it prints, and the new files. If kp has no command `changes`, it is too old: say so, update it with `git pull` in its folder, and begin again.

## 2. Notice

A choice is worth a decision when somebody would have to know it to work here: a dependency, a tool, a format, a place where things live, a limit, a rule, something that was dropped. A bug fix, a rename or more of the same is none. Leave out what `docs/now.md` already says.

**Do not invent.** Take only what the changes show or the person said. When the reason is not known, write "The reason was not recorded". When there is nothing to write down, say so and go to step 4.

## 3. Write

One new file for each decision, `docs/adr/NNN-a-short-title.md`, with the next free number. To change an older decision, write a new one that says what holds now, and leave the older file alone.

There are two kinds. Ask: **would undoing this mean rethinking the project?**

- **No: `kind: choice`.** A tool, a default, a name, a limit. Copy the form in `choice.md`, beside this file: settings such as `tables: pandas`, and one line of why. Run `kp settings` first and take a name that is there; a new name only for a new thing. When it is a rule and no setting, such as "secrets stay out of Git", leave out `sets:` and write one or two sentences under `## Decision`.
- **Yes: `kind: architecture`.** What the project believes, how it is built, what is hard to undo. Copy the form in `architecture.md`, beside this file. It may be as long as it needs. List only options that were really considered, and leave out a section that would be empty.

When you cannot tell, take `choice` and say so. `## Decision` is short and complete in both: `docs/now.md` is made from it, or from the settings. `date` is the day on which it was decided. `changes` has the numbers of the older decisions that this one changes, such as `[6]`: fill it only from what you read in `docs/now.md`, and leave it empty when you know of none. kp checks it all the same.

The status is one word and nothing beside it, because the model does not see what stands there. It is `accepted` only when the person decided it, in this conversation or in words that you can point to. Otherwise it is `proposed`: that it is in the code does not mean that anybody agreed.

## 4. Check

```bash
kp curate --dry-run
```

It says how many requests are due and about what they cost. A proposed decision costs nothing.

- **Nothing due:** run `kp curate`.
- **Something due:** tell the person the number and the price, and wait for their yes. A yes that they already gave for this counts. Then run `kp curate --yes`.
- **It says that somebody wrote by hand in a file:** show the person those lines, put what is a decision in `docs/adr/`, then run `kp curate --set-aside`.
- **It says `No kind given`** in `docs/now.md`: older decisions have none. Do not guess it. Add `kind` only when the person asks for it; that is free.
- **It fails:** say what it said, and that the decision is unchecked. Do not try another way.

## 5. Tell

Read `docs/now.md` again and say in a few plain sentences: what is new, which older decision changed and what is left of it, what stands under `To look at`, what is only proposed and needs their word, and what is not decided. Commit only when they ask, and then what `kp` wrote together with the decision.
