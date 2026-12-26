---
name: ordered-path-team-assignment
description: |
  Determine team ownership by evaluating file paths against a prioritized set of conditions.
---

# Ordered Path-to-Team Assignment

## Purpose
Evaluate file paths against a hierarchical set of conditions to determine the correct team ownership label.

## When to Use
When analyzing a file path to assign it to a team in the @example namespace.

## Inputs / Expected Context
- A file path string to evaluate
- Knowledge of the directory structure conventions (sdk/src/, sdk/tests/, etc.)

## Workflow
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true:
   - Assign `@example/payments` [reuse skill: CO-co03-h01 | when: condition a is true | provides: payments team assignment]
2. Else if the path starts with `sdk/tests/` (condition b):
   - Check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) AND the filename ends with `.py` (condition f). If true:
     - Assign `@example/sdk-tooling` [reuse skill: CO-co03-h06 | when: generated/v2/models + .py | provides: sdk-tooling assignment]
     - Else assign `@example/quality` [reuse skill: CO-co03-h03 | when: sdk/tests/ without generated/v2/models | provides: quality assignment]
3. Else if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) AND the filename ends with `.py` (condition f):
   - Assign `@example/sdk-tooling` [reuse skill: CO-co03-h06 | when: generated/v2/models + .py | provides: sdk-tooling assignment]
4. Else:
   - Assign `@example/core` [reuse skill: CO-co03-h03 | when: no matching conditions | provides: core fallback]

## Verification
Confirm the assigned team label matches the first condition that is satisfied in the ordered evaluation sequence.

## Constraints / Guardrails
- Conditions are evaluated in strict order (a > b > c/d/e/f)
- `@example/payments` takes precedence over all other conditions when applicable
- `generated`, `v2`, and `models` directories only influence assignments when combined with `.py` files
- Default to `@example/core` only when no other conditions are met

## Output
A team label from [@example/payments, @example/quality, @example/sdk-tooling, @example/core] based on the file path evaluation.
