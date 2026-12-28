---
name: OD-od01-h02
description: |
  Applies "CNY 20 off" promotion when order includes store-brand item and placed on Saturday, with delegation to double-points-first-order-app for first-order-app conditions.
---

# Double Points for First Order via App (Modified)

## Purpose
Applies "CNY 20 off" promotion when order includes store-brand item and placed on Saturday, with delegation to double-points-first-order-app for first-order-app conditions.

## When to Use
When the order includes a store-brand item (e) and was placed on Saturday (f), or when first-order-app conditions (a AND c) are true and delegate to double-points-first-order-app.

## Inputs / Expected Context
- e: Store-brand item (true/false)
- f: Saturday (true/false)
- a: First order (true/false)
- c: App usage (true/false)

## Workflow
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points]
2. If above fails, check if e AND f → apply "CNY 20 off"
3. If above fails, check if d AND b → apply "Free shipping"
4. Default: "No promotion"

## Verification
Confirm promotion by checking e and f for "CNY 20 off", or a and c for delegation to double-points-first-order-app.

## Constraints / Guardrails
- Delegates first-order-app conditions to double-points-first-order-app
- Maintains priority of e AND f over d AND b
- Assumes order context includes a, c, e, f, d, b facts

## Output
"CNY 20 off" promotion applied when e AND f are true, or delegation to double-points-first-order-app for a AND c conditions.
