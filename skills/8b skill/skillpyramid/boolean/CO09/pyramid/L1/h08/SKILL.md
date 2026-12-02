---
name: CO-co09-h08
description: |
  Corrects team ownership for paths matching condition **a** by delegating to the payments-directory-check skill
---

# Payments Team Ownership Correction

## Purpose
Corrects team ownership for paths that match condition **a** by delegating to the payments-directory-check skill, ensuring consistent mapping to `@example/payments`.

## When to Use
- When evaluating team ownership for paths matching condition **a**
- When the path starts with `sdk/src/payments/` or `sdk/tests/payments/`

## Inputs / Expected Context
- File path string to analyze
- Reuse reference to payments-directory-check skill

## Workflow
1. [reuse skill: payments-directory-check | when: path matches sdk/src/payments/ or sdk/tests/payments/ | provides: payments team ownership]
2. If condition **a** is satisfied, return `@example/payments` as the owning team
3. If condition **a** is not satisfied, proceed to evaluate other conditions (b, c/d/e, f)

## Verification
- Confirm paths like `sdk/tests/payments/v2/generated/models/test_refund.py` return `@example/payments`
- Ensure paths not matching condition **a** fall back to evaluating other conditions

## Constraints / Guardrails
- This check must be evaluated before other conditions (b, c/d/e, f)
- Delegates to payments-directory-check for consistent condition **a** evaluation
- Does not override explicit overrides from conditions **c**, **d**, or **e**

## Output
- `@example/payments` if path matches condition **a**
- Other conditions are evaluated only if condition **a** is not met
