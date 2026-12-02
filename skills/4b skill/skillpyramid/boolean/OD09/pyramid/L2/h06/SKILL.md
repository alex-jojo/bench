---
name: OD-od09-h06
description: |
  Applies "Double points" promotion when an order is placed via the app (c) and includes a store-brand item (e). Delegates to the shared "CNY 20 off" and "Double points membership first condition" skills for promotion evaluation.
---

# OD-od09-h06: App + Store-Brand Item Promotion

## Purpose
Applies "Double points" promotion when an order is placed via the app (c) and includes a store-brand item (e). Delegates promotion evaluation to shared skills for "CNY 20 off" and membership-based promotions.

## When to Use
When evaluating promotions, first check if a (first order), c (app), and d (subtotal ≥ CNY 200) are true and evaluated first. If not, check if c (app) and e (store-brand item) are true. If so, delegate to shared skills for membership-based promotions.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. Check if a (first order), c (app), and d (subtotal ≥ CNY 200) are all true and evaluated first in the sequence. If so, [reuse skill: cny-20-off-first-condition | when: a, c, d are true and evaluated first | provides: CNY 20 off].
2. If not, check if c (app) and e (store-brand item) are true.
3. If both are true, evaluate the promotion sequence:
   a. Check if membership status (b) is true and is the first true condition.
   b. If so, [reuse skill: double-points-membership-first-condition | when: b = true and is first condition | provides: Double points promotion].
   c. If not, apply "Double points" promotion as per the app + store-brand item condition.

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true, c = true, d = true, and this condition is evaluated first
- If not, confirm "Double points" is applied when c = true and e = true
- Ensure shared skills are used when membership status is true and first condition

## Constraints / Guardrails
- Only applies when c = true and e = true after checking a, c, d first
- Delegates to cny-20-off-first-condition when a, c, d are true and evaluated first
- Delegates to double-points-membership-first-condition when b = true and is first condition
- Does not apply if other conditions (a, d, f) are evaluated first
- Maintains original logic for non-membership cases

## Output
"Double points" promotion applies when the order is placed via the app (c) and includes a store-brand item (e), with "CNY 20 off" applied when a, c, d are true and evaluated first.
