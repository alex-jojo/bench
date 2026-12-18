---
name: sdk-team-assignment
description: |
  Determines the team for a file path based on directory structure and filename patterns.
---

## Purpose
Assigns the correct team to a file path based on specific directory and filename conditions.

## When to Use
When evaluating the ownership of a file path in the repository.

## Inputs / Expected Context
A file path string.

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign to `@example/payments`.
2. If condition a is false, check if the path starts with `sdk/tests/` (condition b). If true, assign to `@example/quality`.
3. If conditions a and b are false, check if any directory component is `generated`, `v2`, or `models` (conditions c, d, e). If true, assign to `@example/sdk-tooling`.
4. If none of the above conditions are met, default to `@example/core`.

## Verification
Confirm that the path is evaluated in the order of conditions a, b, c, d, e, and the default is applied when necessary.

## Constraints / Guardrails
- Conditions are evaluated in the specified order.
- The default is only used when none of the conditions are met.
- The filename ending with `.py` (condition f) does not affect the team assignment directly unless specified.

## Output
The team name assigned to the file path.
