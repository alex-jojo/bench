---
name: sdk-team-ownership-rules
description: |
  Determines team ownership based on file path patterns using ordered conditions.
---

# Team Ownership Determination

## Purpose
Assign file paths to the correct team based on hierarchical path patterns and evaluation order.

## When to Use
- When determining team ownership for files in the SDK repository
- For paths matching specific directory structures or file extensions

## Inputs / Expected Context
- File path string
- Team ownership rules defined by path patterns

## Workflow
1. **Check condition a**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition b**: If path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c/d/e**: If path contains `generated`, `v2`, or `models` directories at any depth, assign to `@example/sdk-tooling`.
4. **Default (condition f)**: If filename ends with `.py`, assign to `@example/core`.

## Verification
- Confirm path matches expected condition
- Validate team assignment aligns with evaluation order
- Ensure no overlapping conditions override expected results

## Constraints / Guardrails
- Conditions are evaluated in strict order (a → b → c/d/e → f)
- No directory or file name assumptions beyond explicit patterns
- Overrides only occur when higher-priority conditions are met

## Output
- Team ownership label from `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`
