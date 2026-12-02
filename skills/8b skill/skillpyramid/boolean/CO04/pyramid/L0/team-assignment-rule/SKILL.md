---
name: team-assignment-rule
description: |
  Determines the owning team based on a hierarchical priority of path conditions.
---

# Team Assignment Rule

## Purpose
Assigns the correct team to a file path based on a priority list of directory and filename conditions.

## When to Use
When determining the owning team for a file path in the SDK repository.

## Inputs / Expected Context
A file path string that may contain directories and a filename.

## Workflow
1. **Check condition a**: If the path starts with `sdk/tests/payments/` or `sdk/src/payments/`, the team is `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), the team is `@example/quality`.
3. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, the team is `@example/core`.

## Verification
Confirm that the path meets the first true condition in the priority list and that the assigned team matches the expected outcome.

## Constraints / Guardrails
- Conditions are evaluated in strict priority order.
- Filename extensions (e.g., `.py`) are not considered unless explicitly tied to a condition.
- Overlapping conditions (e.g., `sdk/tests/payments/`) are resolved by the priority order.

## Output
The team name (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) assigned to the file path.
