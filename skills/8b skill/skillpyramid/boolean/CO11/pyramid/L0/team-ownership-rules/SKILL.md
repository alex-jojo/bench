---
name: team-ownership-rules
description: |
  Determines team ownership based on path conditions and evaluation order.
---

# Team Ownership Rules

## Purpose
Assigns the correct team to a file path based on predefined conditions and prioritization rules.

## When to Use
When evaluating file paths in the repository to determine team ownership.

## Inputs / Expected Context
A file path string to be analyzed for team ownership.

## Workflow
1. **Check Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` and no earlier condition matched, assign to `@example/quality`.
3. **Check Conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Verification
- Confirm that the first matching condition determines the team.
- Validate that conditions are evaluated in the specified order.
- Ensure the default applies when no conditions are met.

## Constraints / Guardrails
- Conditions are evaluated in strict order: a → b → c/d/e → default.
- No overlapping conditions are allowed; each path satisfies exactly one condition.
- Filename extensions (e.g., `.py`, `.ts`) are irrelevant unless part of conditions c/d/e.

## Output
The team name (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) assigned to the file path.
