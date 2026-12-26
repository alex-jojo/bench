---
name: hierarchical-path-team-assignment
description: |
  Determine team ownership through a prioritized evaluation of file path patterns
---

# Hierarchical Path-to-Team Assignment

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## When to Use
When analyzing a file path to assign it to a team, particularly when the path contains combinations of directory patterns and file extensions.

## Inputs / Expected Context
- A file path string to evaluate
- Knowledge of the directory structure conventions (sdk/src/, sdk/tests/, etc.)

## Workflow
1. **Payments Module Check** [reuse skill: CO-co03-h01 | when: condition a is true | provides: payments team assignment]
   - If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments` immediately.

2. **Test File Evaluation** [reuse skill: CO-co03-h03 | when: sdk/tests/ without generated/v2/models | provides: quality assignment]
   - If the path starts with `sdk/tests/`:
     - Check for `generated`, `v2`, or `models` directories **and** `.py` files [reuse skill: CO-co03-h06 | when: generated/v2/models + .py | provides: sdk-tooling assignment]
     - If found, assign `@example/sdk-tooling`
     - Otherwise, assign `@example/quality`

3. **Generated/Model Files Check** [reuse skill: CO-co03-h06 | when: generated/v2/models + .py | provides: sdk-tooling assignment]
   - If any directory contains `generated`, `v2`, or `models` **and** the file ends with `.py`, assign `@example/sdk-tooling`

4. **Default Assignment** [reuse skill: CO-co03-h03 | when: no matching conditions | provides: core fallback]
   - If none of the above conditions are met, assign `@example/core`

## Verification
Confirm the assigned team label matches the first condition that is satisfied in the ordered evaluation sequence.

## Constraints / Guardrails
- Conditions are evaluated in strict order: **a > b > c/d/e/f**
- `@example/payments` takes precedence over all other conditions when applicable
- `generated`, `v2`, and `models` directories only influence assignments when combined with `.py` files
- Default to `@example/core` only when no other conditions are met

## Output
A team label from [@example/payments, @example/quality, @example/sdk-tooling, @example/core] based on the file path evaluation.
