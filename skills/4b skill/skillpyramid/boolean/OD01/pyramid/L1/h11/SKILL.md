---
name: OD-od01-h11
description: |
  The order meets **a (first order)**, which is the first condition. Since this is true, the promotion is **"Double points"**. The submitted label "Free shipping" was incorrect.
---

The order meets **a (first order)**, which is the first condition. Since this is true, the promotion is **"Double points"**. The submitted label "Free shipping" was incorrect. 

**Skill**: If the customer's order is their first (a = true), the promotion is "Double points".  
**Unresolved alternative**: If the first condition is not met, check "c (app) AND d (subtotal ≥ 200)" for "CNY 20 off", or "f (Saturday)" for "Free shipping".  
**Instance-specific guidance**: The order's first-order status overrides other conditions.

# OD-od01-h11

## Purpose
Determine the promotion for an order based on first-order status and other conditions.

## When to Use
When the customer's order is their first (a = true), the promotion is "Double points". If the first condition is not met, check other conditions.

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- d: Merchandise subtotal before discounts and excluding shipping (≥ CNY 200)
- f: Order placed on Saturday or Sunday (true/false)

## Workflow
1. Check if the order is a first order (a = true).
2. If a is true, apply "Double points" promotion.
3. If a is false, check "c AND d" for "CNY 20 off" or "f" for "Free shipping".
4. Use the first true condition.

## Verification
Confirm the promotion by checking the first order status (a) in the order details.

## Constraints / Guardrails
- Only applies when a is true.
- Overrides other conditions if applicable.
- Assumes the order context includes a, c, d, and f facts.

## Output
"Double points" promotion applied when the order is a first order.
