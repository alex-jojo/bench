---
name: team-ownership-rules
description: |
  Determines team ownership based on file path components with prioritized conditions.
---

# Team Ownership Rules

## Purpose
Assigns file paths to teams based on a prioritized evaluation of directory and filename patterns.

## When to Use
Paths within `sdk/src/`, `sdk/tests/`, or nested directories requiring team classification.

## Inputs / Expected Context
A file path string to evaluate against ownership rules.

## Workflow
1. **Check Condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check Condition b**: If the path starts with `sdk/tests/` (but not `sdk/tests/payments/`), assign to `@example/quality`.
3. **Check Conditions c/d/e**: If any directory component is `generated`, `v2`, or `models`, assign to `@example/sdk-tooling`.
4. **Default**: If none of the above conditions apply, assign to `@example/core`.

## Verification
Validate by checking the first matching condition in the prioritized order. For example:
- `sdk/src/payments/v2/model.ts` → `@example/payments` (Condition a)
- `sdk/tests/orders/test.py` → `@example/quality` (Condition b)
- `sdk/src/orders/generated/model.py` → `@example/sdk-tooling` (Condition c)
- `sdk/src/orders/model.py` → `@example/core` (Default)

## Constraints / Guardrails
- Conditions are evaluated in strict priority order: a > b > c/d/e.
- File extensions (e.g., `.py`, `.ts`) are not considered in this logic.
- Nested directories must be evaluated for all conditions.

## Output
The team name (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the first matching condition.
