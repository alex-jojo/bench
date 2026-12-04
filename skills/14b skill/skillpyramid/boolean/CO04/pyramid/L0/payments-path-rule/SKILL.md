---
name: payments-path-rule
description: |
  Assigns @example/payments for paths starting with sdk/src/payments/ or sdk/tests/payments/
---

# Payments Path Rule

## Purpose
Determine team ownership for files in the payments module by checking if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`

## When to Use
When evaluating file paths for team assignment, particularly for files in the payments module

## Inputs / Expected Context
- File path to evaluate
- Path interpretation rules (conditions a-f)

## Workflow
1. Split the file path into directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
3. If condition a is true, assign @example/payments immediately
4. Ignore other conditions (generated, v2, models, etc.) if condition a is satisfied
5. If condition a is false, proceed to evaluate other conditions in order

## Verification
- Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- Ensure no other conditions override the assignment
- Validate against example paths like `sdk/tests/payments/v1/generated/models/refund.test.ts`

## Constraints / Guardrails
- Condition a takes precedence over all other conditions
- Deeper directory components (generated, v2, models) do not override condition a
- File extension (.py, .ts) is irrelevant if condition a is satisfied

## Output
Team ownership label `@example/payments` for paths matching condition a
