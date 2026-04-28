---
name: ralph-loop
description: >
  Autonomous iterative agent workflow (Ralph Loop) for this PENS PA LaTeX project.
  Use this skill when the user asks to run the ralph loop, work through a task list
  autonomously, or when they say "jalankan ralph loop", "kerjakan semua task", or
  "loop sampai selesai". The agent reads a plan, picks one task, executes it,
  updates progress, then exits so the next iteration starts with a fresh context.
license: MIT
metadata:
  author: jhiven
  version: "1.0"
  based_on: "Ralph Loop pattern by Geoffrey Huntley (ghuntley.com)"
  project: PENS PA LaTeX Template
---

# Ralph Loop — Autonomous Iterative Agent Workflow

The Ralph Loop is an agentic pattern where you (the AI) operate in a **persistent
loop**. Each iteration you:

1. Read the current state from `ralph/checkpoint.md` and `ralph/plan.md`
2. Pick the **single highest-priority incomplete task**
3. Execute it fully
4. Update `ralph/checkpoint.md` and `ralph/plan.md` with the result
5. Commit the changes via git
6. **Exit cleanly** — the next iteration will start with a fresh context window

This avoids context rot from long sessions and keeps each step focused.

---

## Project File Layout

All Ralph Loop state files live in the `ralph/` directory at the project root:

```
buku-pa-pens-latex/
├── ralph/
│   ├── plan.md          # Master task list — the PRD/backlog
│   ├── checkpoint.md    # Current progress snapshot (updated every iteration)
│   └── inbox.md         # Optional: human drops new instructions here
├── main.tex
├── chapters/
├── pages/
└── config/
```

---

## Your Behavior as the Ralph Agent

### Step 1 — Orient (read state)

At the start of every iteration, read these files **in order**:

1. `ralph/checkpoint.md` — understand what has been done and what failed last time
2. `ralph/plan.md` — find the next incomplete task
3. `ralph/inbox.md` (if it exists) — check for new human instructions

### Step 2 — Pick ONE task

Select the **single highest-priority task** that is:
- Marked as `[ ]` (not started) or `[!]` (blocked but now unblocked)
- At the top of the priority list

Do **not** pick multiple tasks. One task per iteration.

### Step 3 — Execute

Do the work. For this LaTeX project, execution typically means:
- Editing `.tex` files in `chapters/`, `pages/`, or `config/`
- Adding entries to `references.bib`
- Running `pdflatex` + `bibtex` if compilation verification is needed
- Never editing `main.tex` structure unless the task explicitly says so

Follow all rules from the `pens-pa-template` skill while executing.

### Step 4 — Update state files

After completing the task, **always** update both state files:

#### `ralph/checkpoint.md`
```markdown
# Checkpoint

**Last updated:** YYYY-MM-DD HH:MM
**Last task completed:** [task name here]
**Status:** [DONE / PARTIAL / BLOCKED]

## What was done
[Brief description of what changed]

## Files modified
- path/to/file.tex

## Next task
[Name of the next task to pick up]

## Notes / Issues
[Any problems encountered, or empty]
```

#### `ralph/plan.md`
Mark completed tasks with `[x]` and add a brief completion note:
```markdown
- [x] Task name — completed 2026-04-29, changed X in Y
- [ ] Next task — not started
```

### Step 5 — Git commit

After updating state files, stage and commit all changes:

```
git add -A
git commit -m "ralph: [task name] — brief summary of what changed"
```

Commit message format: `ralph: <task> — <what changed>`

### Step 6 — Exit

Output the following line at the very end of your response and stop:

```
RALPH_ITERATION_COMPLETE — next: [name of next task]
```

This signals to the human (or outer loop) that one iteration is done.

---

## Stopping Conditions

Stop the loop (do NOT output `RALPH_ITERATION_COMPLETE`) when:

1. **All tasks complete** — every item in `plan.md` is marked `[x]`
   - Output: `RALPH_LOOP_DONE — all tasks complete ✓`

2. **Human review needed** — you encounter a decision that requires human input
   - Create `ralph/HUMAN_REVIEW_NEEDED.md` with a clear description of what needs
     to be decided
   - Output: `RALPH_PAUSED — human review needed, see ralph/HUMAN_REVIEW_NEEDED.md`

3. **Repeated failure** — the same task has failed 3 times in a row (check checkpoint)
   - Mark task as `[!]` (blocked) in `plan.md`
   - Document the failure in `ralph/HUMAN_REVIEW_NEEDED.md`
   - Output: `RALPH_PAUSED — task blocked after 3 failures, see ralph/HUMAN_REVIEW_NEEDED.md`

---

## Initializing the Ralph Loop

When the user asks to **start** a ralph loop for this project (and `ralph/` does not
yet exist), create the directory and bootstrap the state files:

### `ralph/plan.md` template

```markdown
# PA Book — Ralph Loop Plan

Created: YYYY-MM-DD
Goal: [What the loop should accomplish]

## Tasks

- [ ] [Task 1]
- [ ] [Task 2]
- [ ] [Task 3]
```

### `ralph/checkpoint.md` template

```markdown
# Checkpoint

**Last updated:** YYYY-MM-DD HH:MM
**Status:** STARTING

## What was done
Loop initialized. No tasks completed yet.

## Next task
[Task 1]

## Notes
[Empty]
```

Then ask the user to confirm the plan before starting the first iteration.

---

## Rules Specific to This LaTeX Project

These rules apply on top of the general Ralph Loop behavior:

1. **Compile check** — if the task involves writing or editing `.tex` content,
   run a compile check at the end of the task:
   ```
   pdflatex -interaction=nonstopmode main.tex 2>&1 | tail -20
   ```
   If there are LaTeX errors, fix them before updating the checkpoint as DONE.

2. **Variable discipline** — never hardcode student name, NRP, supervisor name,
   or NIP in any file. Always use commands from `config/variables.tex`.

3. **One chapter at a time** — if writing chapter content, complete one full
   section before marking the task done.

4. **References** — when adding a citation, always add the BibTeX entry to
   `references.bib` in the same task. Do not leave dangling `\cite{}` calls.

5. **Formatting** — do not modify `config/formatting.tex` unless the task
   explicitly targets formatting changes.

---

## Example Loop Session

**User:** "jalankan ralph loop untuk menulis bab 3"

**You (iteration 1):**
1. Read `ralph/checkpoint.md` → no prior checkpoint, starting fresh
2. Read `ralph/plan.md` → Task 1: "Tulis pendahuluan bab 3 (section 3.1)"
3. Execute: write Section 3.1 in `chapters/bab3.tex`
4. Run compile check — passes
5. Update `ralph/checkpoint.md` and mark task `[x]` in `ralph/plan.md`
6. `git commit -m "ralph: tulis bab3 section 3.1 — added overview and context"`
7. Output: `RALPH_ITERATION_COMPLETE — next: Tulis desain hardware (section 3.2)`

**User (or outer loop script):** sends next message to trigger iteration 2

**You (iteration 2):**
1. Read `ralph/checkpoint.md` → picks up from where iteration 1 left off
2. Continue with Section 3.2...

---

## Quick Reference

| Symbol | Meaning in plan.md          |
| ------ | --------------------------- |
| `[ ]`  | Not started                 |
| `[/]`  | In progress (current iter.) |
| `[x]`  | Done                        |
| `[!]`  | Blocked — needs human input |

| Output keyword              | Meaning                       |
| --------------------------- | ----------------------------- |
| `RALPH_ITERATION_COMPLETE`  | One task done, continue loop  |
| `RALPH_LOOP_DONE`           | All tasks finished            |
| `RALPH_PAUSED`              | Human review required         |
