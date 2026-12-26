---
name: OD-od09-h12
description: |
  Determines the correct promotion based on order conditions, incorporating the shared "Double points" logic for membership status.
---

# OD-od09-h12 Promotion Determination

## Purpose
Applies the correct promotion based on order conditions, incorporating the shared "Double points" logic for membership status.

## When to Use
When evaluating promotions, first check if the shared "Double points" condition applies (membership is true and is the first true condition). If not, proceed with standard conditions.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: double-points-membership-first-condition | when: b = true | provides: check if membership is true and is the first true condition]
2. If the above condition is met, apply "Double points".
3. Else, check if a = true (first order). If true, apply "Double points".
4. Else, [reuse skill: cny-20-off-first-condition | when: a, c, d are true | provides: apply "CNY 20 off" promotion]
5. Else, check if d or e = true (subtotal or store-brand item). If true, apply "Free shipping".
6. Else, default to "No promotion".

## Verification
Confirm the promotion is "No promotion" by ensuring none of the conditions (a, b & c, d or e) are met and the shared_part condition is not triggered.

## Constraints / Guardrails
- Only applies "Double points" if the shared_part condition is met or a = true.
- Overrides other promotions if the shared_part condition is first true.
- Does not apply if other conditions are evaluated first.

## Output
"Double points" applies if membership is true and is the first true condition. Otherwise, applies "CNY 20 off", "Free shipping", or "No promotion" based on the conditions.
