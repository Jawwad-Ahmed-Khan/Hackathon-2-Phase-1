---
id: 001
title: Define Core CLI Setup
stage: spec
date: 2026-01-02
surface: agent
model: gemini
feature: core-cli-app
branch: 001-core-cli-app
user: user
command: /sp.specify
labels: ["setup", "specification"]
links:
  spec: specs/001-core-cli-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-core-cli-app/spec.md
 - specs/001-core-cli-app/checklists/requirements.md
tests:
 - null
---

## Prompt

Project: Python CLI Task Manager (Todo App) Core principles: Fail Softly: Never show raw stack traces to users; prioritize friendly error recovery. Spec-First: No code is written without a corresponding SPEC.md update. Functional Core: Business logic must be pure functions, separated from CLI command logic. Type Safety: Explicit typing is mandatory for maintainability. Key standards: UI Framework: All terminal output must use the rich library (Tables, Panels). CLI Framework: Use typer for command parsing and arguments. Code Style: Mandatory Python Type Hints (from typing import ...) for all functions. Testing: Every business logic function must have a corresponding pytest case. Data Persistence: Use json with atomic writes to prevent data corruption. Constraints: Language: Python 3.10+ Performance: App launch and command execution must feel instant (<200ms). Dependencies: Strictly limited to typer, rich, and pytest. Success criteria: Zero Crashes: Application handles invalid input (e.g., text for IDs) with a helpful message. 100% Logic Coverage: All core CRUD functions are verified by automated tests. Visual Consistency: Help menus and tables follow a unified color theme.

## Response snapshot

Created feature branch 001-core-cli-app and defined core requirements for CLI, Persistence, and Standards.

## Outcome

- ✅ Impact: Feature specified
- 🧪 Tests: N/A
- 📁 Files: Created spec.md and checklist
- 🔁 Next prompts: /sp.plan
- 🧠 Reflection: Spec created successfully. Technical constraints were heavily integrated as per user request.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
