---
name: co-co09-h12
description: |
  Determines team ownership for paths starting with sdk/tests/ when condition a is not met, using payments-directory-check as a prerequisite
---

# Quality Team Ownership Check

## Purpose
Identifies team ownership for paths starting with `sdk/tests/` when condition a (payments directory) is not met, using the payments-directory-check skill as a prerequisite.

## When to Use
- Paths beginning with `sdk/tests/` but not matching condition a
- Paths requiring quality team ownership when other conditions are not met

## Inputs / Expected Context
- File path string to analyze
- Reuse reference to payments-directory-check for condition a evaluation

## Workflow
1. [reuse skill: payments-directory-check | when: path meets condition a | provides: check for payments directory]
2. If condition a is true, return `@example/payments`
3. If condition a is false, check if path starts with `sdk/tests/`
4. If true, return `@example/quality`
5. If false, evaluate other conditions (generated, v2, models, or .py files)

## Verification
- Confirm paths like `sdk/tests/orders/v2/custom/models/test_dispatch.py` return `@example/quality`
- Ensure paths like `sdk/tests/payments/custom/test.py` return `@example/payments` via condition a
- Validate paths without condition a or b return default team

## Constraints / Guardrails
- Must first evaluate condition a using payments-directory-check
- Prioritizes condition a over condition b
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is not met

## Output
- `@example/payments` if condition a is met
- `@example/quality` if path starts with `sdk/tests/` and condition a is not met
- Other conditions are evaluated only if both a and b are not met
