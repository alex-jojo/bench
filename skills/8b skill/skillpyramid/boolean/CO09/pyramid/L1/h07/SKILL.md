---
name: co09-h07-quality-test-check
description: |
  Determines team ownership for non-payments test paths by checking sdk/tests/ prefix after payments directory validation
---

# Quality Test Path Ownership Check

## Purpose
Identifies team ownership for paths starting with `sdk/tests/` that do not match payments directory structure. This skill delegates to the payments-directory-check skill to first evaluate condition a before applying condition b.

## When to Use
- Paths beginning with `sdk/tests/` that do not match condition a
- Paths that require quality team ownership when payments directory check fails

## Inputs / Expected Context
- File path string to analyze
- Reuse reference to payments-directory-check skill

## Workflow
1. [reuse skill: payments-directory-check | when: path analysis | provides: payments directory check]
2. If condition a is satisfied, return `@example/payments` (delegated to payments-directory-check)
3. If condition a is not satisfied, check if path starts with `sdk/tests/` (condition b)
4. If condition b is satisfied, return `@example/quality`
5. If neither condition applies, evaluate other conditions

## Verification
- Confirm paths like `sdk/tests/orders/v2/generated/models/dispatch.test.ts` return `@example/quality` after payments check
- Ensure paths like `sdk/tests/payments/custom/test.py` return `@example/payments` through delegated check

## Constraints / Guardrails
- Must first evaluate condition a via payments-directory-check before applying condition b
- Does not handle paths that match condition a
- Maintains original condition b priority for non-payments test paths

## Output
- `@example/payments` if condition a applies (via delegation)
- `@example/quality` if condition b applies and condition a does not
