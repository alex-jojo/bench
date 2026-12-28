---
name: OD-od11-h19
description: |
  The order meets fact **a** (first order) and **b** (member) and **c** (ordered via app). The conditions are evaluated in order, and the first true condition determines the promotion. Since **a** is true, the first condition (likely "Double points") applies. The submitted label "Free shipping" was incorrect, ruling out that option. The correct promotion is **"Double points"**.
---

# OD-od11-h19

## Purpose
Determine the applicable promotion based on order conditions, prioritizing the first true condition.

## When to Use
- When the order is a first order (a = true)
- Or when (d and e) are true for "CNY 20 off"
- Or when (d or e or f) are true for "Free shipping"

## Inputs / Expected Context
- a: First order
- b: Member status
- c: Ordered via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item included
- f: Order placed on Saturday or Sunday

## Workflow
1. Check if `a` (first order) is true. If yes, apply "Double points".
2. Else, check if `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true. If yes, apply [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off].
3. Else, check if `d`, `e`, or `f` are true. If yes, apply "Free shipping".
4. Else, apply "No promotion".

## Verification
- Confirm the order meets the first true condition.
- Validate the reuse reference to cny-20-off-store-brand when applicable.

## Constraints / Guardrails
- Only apply "Double points" if a is true.
- "CNY 20 off" takes precedence over "Free shipping" if both conditions are met.
- "Free shipping" is applied only if no higher-priority conditions are met.

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion".
