---
name: od-od04-h04
description: |
  Determines promotion based on store-brand items or subtotal thresholds, delegating subtotal logic to a narrower skill.
---

# Promotion Decision for Store-Brand or Subtotal Thresholds

## Purpose
Applies "Double points" when an order includes a store-brand item (e) or meets the subtotal threshold (d), with subtotal logic delegated to a narrower skill.

## When to Use
When evaluating promotions for orders that include store-brand items or have a subtotal ≥ CNY 200.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand item), f (weekend)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: d | provides: Double points]  
   - If subtotal ≥ CNY 200, apply "Double points" via delegated logic.
2. If step 1 fails, check if the order includes a store-brand item (e).  
   - If true, apply "Double points".
3. If both steps fail, evaluate other conditions (a, b, c, f) in order.  
   - If any condition is true, apply corresponding promotion.
4. If all conditions fail, default to "No promotion".

## Verification
- Confirm "Double points" is applied when d or e is true.
- Validate delegation of d logic to check-subtotal-threshold.
- Ensure other conditions (a, b, c, f) are evaluated only if d and e are false.

## Constraints / Guardrails
- Delegates subtotal logic (d) to check-subtotal-threshold; handles store-brand logic (e) internally.
- Prioritizes d over other conditions due to delegation.
- Does not override promotions from other conditions if they apply.

## Output
Promotion label: "Double points" (for d or e), or other applicable promotion based on remaining conditions.
