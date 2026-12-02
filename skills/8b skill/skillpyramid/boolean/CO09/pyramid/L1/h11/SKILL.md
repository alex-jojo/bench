---
name: CO-co09-h11
description: |
  Determines team ownership for paths starting with `sdk/tests/` after verifying they don't match the higher-priority `sdk/tests/payments/` pattern using a shared atomic check
---

# SDK Test Path Ownership Check

## Purpose
Identifies if a path starts with `sdk/tests/` but doesn't match the higher-priority `sdk/tests/payments/` pattern, assigning it to `@example/quality` after verifying against a shared payments directory structure check.

## When to Use
- Paths beginning with `sdk/tests/` but not matching `sdk/tests/payments/`
- Paths that don't meet other priority conditions (a, c/d/e, f)

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: payments team detection]
2. If condition a is satisfied, return `@example/payments`
3. If not, check if path starts with `sdk/tests/`
4. If true, return `@example/quality`
5. If false, evaluate other conditions (b, c/d/e, f)

## Verification
- Confirm paths like `sdk/tests/orders/v1/custom/models/dispatch.test.ts` return `@example/quality`
- Ensure paths like `sdk/tests/payments/custom/test.py` are correctly routed to `@example/payments` via condition a

## Constraints / Guardrails
- Must evaluate condition a (payments-directory-check) first before condition b (sdk/tests/)
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied
- Fallback to other conditions only if a and b are not met

## Output
- `@example/payments` if path matches condition a
- `@example/quality` if path starts with `sdk/tests/` but doesn't match condition a
- Other conditions are evaluated only if a and b are not met
