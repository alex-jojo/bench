---
name: CO-co03-h08
description: |
  Delegates to ordered-path-evaluation for team assignment based on condition a (immediate `payments` directory after `sdk/src/` or `sdk/tests/`).
---

# Payment Path Ownership Rule

## Purpose
Assign file paths to `@example/payments` when the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, using the shared path evaluation logic.

## When to Use
When evaluating file paths that directly fall under the `payments` directory in either `sdk/src/` or `sdk/tests/` structures.

## Inputs / Expected Context
- A file path to evaluate
- The shared `ordered-path-evaluation` skill must be available for reuse

## Workflow
[reuse skill: ordered-path-evaluation | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment based on condition a]

## Verification
- Confirm that paths like `sdk/src/payments/v1/generated/models/refund.py` correctly trigger condition a in the shared evaluation logic
- Ensure no local override logic exists in this skill

## Constraints / Guardrails
- Only applies when condition a is explicitly triggered
- Does not handle deeper directory conflicts (e.g., `generated`/`models` components)

## Output
- `@example/payments` when condition a is met, otherwise delegates to subsequent conditions in the shared evaluation sequence
