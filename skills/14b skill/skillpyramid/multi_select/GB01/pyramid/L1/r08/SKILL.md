---
name: multi-select-gb01-r08
description: |
  Provisional Gift-Packing Skill for Profile-17 with core rule delegation
---

# Provisional Gift-Packing Skill for Profile-17

## Purpose
Pack items based on order attributes while delegating core conditional inclusions to shared rules

## When to Use
Used for gift-box assembly when:
- Order slip includes `birthday`, `gift_wrap`, and `courier` attributes
- Profile-specific rules apply for additional items

## Inputs / Expected Context
- Order slip with `birthday`, `gift_wrap`, and `courier` attributes
- Access to shelf items a, b, c, d, e, f, x, y
- Delegation to [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: conditional inclusion of c/e/f]

## Workflow
1. [reuse skill: core-packing-rules | when: birthday/gift_wrap/courier attributes | provides: conditional inclusion of c/e/f]
2. Pack `a` (Tea) and `b` (Cookies) **only if** their inclusion is confirmed by additional data (not established here)
3. Seal the box when all required items are packed

## Verification
- Confirm presence of item c when `birthday` is true (via core rules)
- Confirm presence of item e when `gift_wrap` is true (via core rules)
- Confirm presence of item f when `courier` is true (via core rules)
- Confirm presence of `a` and `b` if their inclusion is validated by external data
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Only handles items a, b, and delegates c/e/f to core rules
- Does not modify or validate items d, x, y (excluded in R08)
- Must be used with explicit validation for a and b before packing

## Output
Exactly one unit each of required items a, b, c, e, and f (when applicable) added to the gift box according to profile-specific rules and core conditional logic
