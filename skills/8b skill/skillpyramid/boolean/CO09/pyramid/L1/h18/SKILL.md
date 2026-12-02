---
name: co-co09-h18
description: |
  Determines team ownership for paths in sdk/tests/payments/ by reusing payments-directory-check
---

# Team Ownership for Payments Test Paths

## Purpose
Identifies the owning team for file paths in `sdk/tests/payments/` by reusing the payments-directory-check skill.

## When to Use
- Paths beginning with `sdk/tests/payments/`
- Paths that meet condition **a** (payments directory immediately after sdk/tests/)

## Inputs / Expected Context
- File path string to analyze
- Access to the payments-directory-check skill

## Workflow
1. [reuse skill: payments-directory-check | when: path starts with sdk/tests/payments/ | provides: payments team ownership]
2. Return the result from the payments-directory-check skill

## Verification
- Confirm paths like `sdk/tests/payments/v2/models/test.py` correctly return `@example/payments`
- Ensure the skill correctly delegates to payments-directory-check when condition a is met

## Constraints / Guardrails
- Only applies to paths in `sdk/tests/payments/`
- Relies on payments-directory-check for condition a evaluation
- Does not handle paths that meet other conditions (b, c/d/e, f)

## Output
- `@example/payments` for paths meeting condition a
- Maintains original context-specific details while delegating condition a evaluation
