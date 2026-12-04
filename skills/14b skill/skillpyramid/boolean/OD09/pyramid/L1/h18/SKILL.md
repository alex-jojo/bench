---
name: od-od09-h18
description: |
  Apply "CNY 20 off" promotion when conditions d AND e are met, using shared promotion evaluation logic.
---

# Apply CNY 20 Off Promotion (H18)

## Purpose
Determine if the "CNY 20 off" promotion applies based on the shared promotion evaluation hierarchy.

## When to Use
When the merchandise subtotal is ≥ CNY 200 (d) and the order contains a store-brand item (e), but only after confirming no higher-priority promotions (a AND b, d AND e) were triggered first.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion selection | provides: promotion evaluation hierarchy]
1. Delegate to the shared promotion evaluation logic to check conditions in priority order: a AND b → d AND e → f AND c
2. If the shared evaluation returns "CNY 20 off", apply it (this occurs when f AND c are true and no higher-priority conditions were met)

## Verification
Confirm the shared promotion evaluation logic is used strictly in the defined priority sequence, and "CNY 20 off" is only applied when f AND c are true and no higher-priority promotions apply.

## Constraints / Guardrails
- Cannot override the shared promotion evaluation hierarchy
- "CNY 20 off" is only applicable as a fallback after higher-priority conditions are explicitly checked
- Must ensure c (app placement) is true for this promotion to be valid

## Output
Either "CNY 20 off" (if conditions f AND c are true and no higher-priority promotions apply) or a different promotion based on the shared evaluation hierarchy
