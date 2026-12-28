---
name: OD-od11-h13
description: |
  Evaluates order conditions to apply promotions, delegating "CNY 20 off" to a reusable rule for store-brand items and subtotal thresholds.
---

# OD-od11-h13: Promotion Logic for Orders

## Purpose
Applies promotions based on order conditions, delegating the "CNY 20 off" rule to a reusable skill for store-brand items and subtotal thresholds.

## When to Use
- When the order meets any of the three defined conditions (first order/app order, member/subtotal, store-brand/weekend)
- Default applies when none of the conditions are met

## Inputs / Expected Context
- a: First order
- b: Membership status
- c: Order via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Order placed on weekend

## Workflow
1. Check if **a and c** are both true → apply **Double points**.
2. [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off]
3. Check if **e and f** are both true → apply **Free shipping**.
4. Default: apply **No promotion**.

## Verification
- Confirm the order meets the conditions for promotion application.
- Validate the reuse reference correctly delegates to the "CNY 20 off" rule for store-brand items and subtotal thresholds.

## Constraints / Guardrails
- Reuse reference ensures "CNY 20 off" is applied only when d and e are true.
- Higher-priority conditions (e.g., "Double points") take precedence over lower-priority ones.
- Default applies only when all conditions fail.

## Output
Promotion applied based on order conditions, with "CNY 20 off" delegated to the reusable rule for store-brand items and subtotal thresholds.
