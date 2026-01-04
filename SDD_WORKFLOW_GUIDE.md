# Understanding the Spec-Driven Development (SDD) Structure

This project uses a **Spec-Driven Development (SDD)** workflow. This means that code is not written until the requirements, architecture, and implementation steps are explicitly defined in documentation.

This approach is critical for maintaining quality, ensuring scalability, and enabling AI agents (like me) to assist you effectively.

---

## 1. The `@specs` Directory: The "Brain" of the Feature

The `specs/` folder contains the **Source of Truth** for every feature in the application. It is organized by feature branches (e.g., `specs/001-core-cli-app/`, `specs/002-cli-todo-app/`).

### Why is it important?
Instead of keeping requirements in your head or scattered tickets, everything lives here. This allows developers (and AI) to know exactly *what* to build without guessing.

### Key Files & Their Purpose

| File | Purpose | Why we use it |
| :--- | :--- | :--- |
| **`spec.md`** | **Requirements & User Stories** | Defines **what** we are building from a user's perspective. Contains User Stories, Functional Requirements (FRs), and Success Criteria. |
| **`plan.md`** | **Architecture & Design** | Defines **how** we will build it. Contains technical decisions, stack choices, project structure, and constitution checks. |
| **`tasks.md`** | **Action Plan** | Break down the work into small, testable steps (Phases). Used to track progress (`[x]`) and ensure no step is skipped. |
| **`research.md`** | **Decisions (ADRs)** | Records *why* we made certain technical choices (e.g., "Why Typer instead of Click?"). Prevents re-debating settled decisions. |
| **`data-model.md`** | **Schema Definitions** | Defines the shape of data (Entities, JSON schemas, Database tables) before writing code. |
| **`contracts/`** | **Interface Contracts** | Defines API signatures, CLI commands, and function inputs/outputs. Ensures frontend/CLI agrees with backend/core before coding. |

---

## 2. The `@.specify` Directory: The "Operating System"

The `.specify/` folder contains the **Machinery** that runs the development process. It ensures consistency and enforces rules.

### Why is it important?
It standardizes the workflow. Whether you or an AI agent creates a new feature, the process is identical.

### Key Components

#### A. `memory/constitution.md` (The "Laws")
This is the highest authority in the project. It defines **non-negotiable principles**, such as:
- "Fail Softly" (No stack traces to users).
- "Functional Core, Imperative Shell".
- "Test-First".
*If code violates the Constitution, it must be rejected.*

#### B. `templates/` (The "Forms")
Contains the blueprints for all documents (`spec-template.md`, `plan-template.md`, etc.).
- **Benefit**: You don't start from a blank page. Every feature spec has the same structure, ensuring you don't forget "Edge Cases" or "Success Criteria".

#### C. `scripts/` (The "Tools")
Automation scripts (PowerShell/Bash) to manage the workflow:
- `create-new-feature.ps1`: Sets up the folder structure and templates for a new feature.
- `update-agent-context.ps1`: Reads the current `plan.md` and updates the AI's context (e.g., `GEMINI.md`) so it knows the latest tech stack.
- `check-prerequisites.ps1`: Ensures you have a `spec` before a `plan`, and a `plan` before `tasks`.

---

## 3. How It Helps Us in Development

### 1. Context Loading for AI
When you ask me to "fix a bug" or "add a feature," I don't guess. I read `@specs/.../spec.md` to understand the goal and `@specs/.../contracts/` to understand the code boundaries. This drastically reduces hallucinations and bad code generation.

### 2. "Measure Twice, Cut Once"
By writing the `plan.md` and `contracts` first, we catch architectural issues before writing a single line of Python. This prevents painful refactoring later.

### 3. Traceability
- **Code** implements **Tasks**.
- **Tasks** fulfill **Requirements**.
- **Requirements** deliver **User Stories**.
You can trace every line of code back to a specific business need.

---

## Summary Workflow

1.  **Define**: Run `create-new-feature` -> Write `spec.md` (What are we building?).
2.  **Design**: Run `sp.plan` (conceptually) -> Write `plan.md` & `data-model.md` (How do we build it?).
3.  **Breakdown**: Write `tasks.md` (Step-by-step checklist).
4.  **Implement**: Code the solution following `tasks.md`, marking items as `[x]` as you go.
