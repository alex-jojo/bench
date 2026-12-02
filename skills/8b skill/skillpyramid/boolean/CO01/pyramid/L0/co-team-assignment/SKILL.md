---
name: co-team-assignment
description: |
  Determines team ownership based on path patterns with prioritized conditions.
---

# Team Assignment Based on Path Patterns

## Purpose
Assigns the correct team to a file path based on predefined conditions, ensuring the highest priority condition determines ownership.

## When to Use
When evaluating file ownership in the SDK repository, this skill provides the team assignment logic based on path patterns.

## Inputs / Expected Context
A file path string to evaluate for team assignment.

## Workflow
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/core`.
3. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
4. **Default**: If none of the above conditions are met, assign to `@example/core`.

## Verification
Confirm the team assignment by checking the path against the prioritized conditions in order. The first matching condition dictates the team.

## Constraints / Guardrails
- Conditions are evaluated in strict order: a → c/d/e → b → default.
- The presence of `generated`, `v2`, or `models` in any directory level triggers `@example/core` unless overridden by a higher-priority condition.
- `@example/payments` takes precedence over all other conditions when applicable.

## Output
The team name (`@example/payments`, `@example/core`, `@example/quality`, or `@example/core` as default).
