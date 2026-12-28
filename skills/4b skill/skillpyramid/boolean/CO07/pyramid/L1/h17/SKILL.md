---
name: CO-co07-h17
description: |
  Determines the team for a file path by delegating to the path-team-determination skill.
---

# CO-co07-h17

## Purpose
Delegates path team determination to a standardized skill for consistent analysis.

## When to Use
- When evaluating file paths for team assignment.
- When the path structure requires condition-based team determination.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/models/refund.py`).

## Workflow
[reuse skill: path-team-determination | when: determining team for file path | provides: team label]

## Verification
- Confirm the skill returns `@example/payments` for paths like `sdk/src/payments/v1/models/refund.py`.
- Ensure it correctly identifies `@example/core` for paths with `generated`, `v2`, or `models` components.

## Constraints / Guardrails
- Delegates to path-team-determination skill as defined in the workflow.
- Maintains condition evaluation order (a → b → c → d → e → default).
- File extensions do not influence team determination.

## Output
The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
