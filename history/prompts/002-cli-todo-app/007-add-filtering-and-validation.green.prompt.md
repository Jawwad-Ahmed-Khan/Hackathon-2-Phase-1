---
id: 007
title: add-filtering-and-validation
stage: green
date: 2026-01-03
surface: agent
model: gemini-2.0-flash-exp
feature: cli-todo-app
branch: main
user: Jawwad
command: implementation
labels: ["cli", "filtering", "validation"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - todo_app/cli.py
 - todo_app/core.py
tests:
 - Manual shell verification (list --completed, --pending)
 - Manual shell verification (double complete error)
---

## Prompt

pls add options list down all completed task, not completed task , list down all task and make cleare exception for example by mistake during marking of task complition i select already complete

## Response snapshot

Added `--completed` and `--pending` flags to the `list` command. Implemented `TaskAlreadyCompletedError` to handle attempts to complete an already done task. Verified with manual tests.

## Outcome

- ✅ Impact: Users can now filter tasks by status and receive clear feedback when trying to complete an already completed task.
- 🧪 Tests: Verified functionality using shell commands for all scenarios (filtering and error handling).
- 📁 Files: Modified `todo_app/cli.py` and `todo_app/core.py`.
- 🔁 Next prompts: None.
- 🧠 Reflection: The changes were modular and easily integrated into the existing Typer CLI and core logic.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
