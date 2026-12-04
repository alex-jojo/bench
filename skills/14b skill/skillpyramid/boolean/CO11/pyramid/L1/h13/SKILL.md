---
name: CO-co11-h13
description: |
  Assign team ownership for paths starting with `sdk/tests/` using a priority-based hierarchy.
---

# SDK Tests Path-to-Team Mapping

## Purpose
Determine team ownership for file paths starting with `sdk/tests/` by delegating to a shared priority-based evaluation system.

## When to Use
When analyzing file paths that begin with `sdk/tests/` to assign them to teams like `@example/sdk-tooling` or `@example/quality`.

## Inputs / Expected Context
- A file path string starting with `sdk/tests/`
- Knowledge of directory structure components (`v2`, `models`, `generated`)
- Filename extension (e.g., `.py`)

## Workflow
1. **Check prefix**: If the path starts with `sdk/tests/`, delegate evaluation to the shared priority hierarchy.
2. **Reuse shared logic**: [reuse skill: priority-based-path-to-team-mapping | when: path starts with sdk/tests/ | provides: team assignment based on priority hierarchy]

## Verification
Confirm that paths starting with `sdk/tests/` are evaluated by the shared priority logic, resulting in `@example/sdk-tooling` for paths containing `generated`/`v2`/`models` with `.py` files, and `@example/quality` otherwise.

## Constraints / Guardrails
- Ensure delegation to the shared skill respects its priority hierarchy (a > b > c/d/e > f).
- Do not assume `.py` files in `sdk/src/` paths map to `@example/sdk-tooling` unless condition `b` (tests prefix) is explicitly met.

## Output
A team label (`@example/sdk-tooling` or `@example/quality`) determined by the shared priority-based hierarchy.
