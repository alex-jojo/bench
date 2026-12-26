---
name: CO-co10-h16
description: |
  Determines the team based on file path analysis, using the `payments-directory-check` skill for `sdk/src/payments/` paths and condition b for `sdk/tests/` paths.
---

# File Path Team Determination

## Purpose
Identifies the correct team label based on file path analysis, using the `payments-directory-check` skill for `sdk/src/payments/` paths and condition b for `sdk/tests/` paths.

## When to Use
- When evaluating file paths to determine ownership teams.
- Specifically for paths starting with `sdk/src/payments/` or `sdk/tests/`.

## Inputs / Expected Context
- A file path to analyze (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`).

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with `sdk/src/payments/` | provides: team determination for `@example/payments`]
2. If the above skill returns false, check if the path starts with `sdk/tests/` (condition b).
3. If condition b is true, assign the team to `@example/quality`.
4. If none of the above conditions are met, evaluate remaining conditions (c, d, e, f) in order.

## Verification
- Confirm the `payments-directory-check` skill correctly identifies `sdk/src/payments/` paths.
- Validate that condition b is applied when the path starts with `sdk/tests/`.
- Ensure all six facts (a, b, c, d, e, f) are evaluated in order of priority.

## Constraints / Guardrails
- The `payments-directory-check` skill is evaluated first in the hierarchy.
- Condition b (starting with `sdk/tests/`) overrides other conditions if true.
- File extensions (e.g., `.ts`, `.py`) do not influence team determination.

## Output
The team label (`@example/payments` or `@example/quality`) based on the file path analysis.
