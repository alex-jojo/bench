---
name: OD-od01-h19
description: |
  Applies promotion rules based on customer membership, store-brand items, and subtotal, with reuse of the double-points-first-order-app skill for first-order app promotions.
---

# Double Points for First Order via App

## Purpose
Provides promotion rules based on customer membership, store-brand items, and subtotal, incorporating a reusable double points promotion for first orders via the app.

## When to Use
When evaluating promotion rules for an order, check for first-order app usage (a and c) first, then store-brand items (e), then subtotal (d). Default to "No promotion" if none apply.

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)
- e: Store-brand item (true/false)
- d: Subtotal ≥ CNY 200 (true/false)

## Workflow
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points]  
   - If first order (a) and app usage (c) are true, apply "Double points" promotion.
2. If no promotion from step 1, check if order includes a store-brand item (e is true). If so, apply "CNY 20 off".
3. If no promotion from step 2, check if subtotal is at least CNY 200 (d is true). If so, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Verification
Confirm the promotion by checking the order's a, b, c, e, and d facts in the context. Ensure the reuse reference to double-points-first-order-app is correctly applied when a and c are true.

## Constraints / Guardrails
- The reuse reference to double-points-first-order-app only applies when a and c are both true.
- Other promotion rules (e and d) are evaluated only if the first condition (a and c) is false.
- Assumes the order context includes all required facts (a, b, c, e, d).

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the order's conditions and reuse of the double-points-first-order-app skill.
