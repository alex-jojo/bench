---
name: OD-od05-h09
description: |
  The order meets the condition of being a first order (a = true) and placed via the app (c = true), which together satisfy the first condition. This triggers the "Double points" promotion. The user submitted "No promotion", which is incorrect, confirming the correct promotion is "Double points".
---

# OD-od05-h09

## Purpose
Applies "Double points" promotion when the order is a first order and placed via the app.

## When to Use
When the order is a first order (a = true) and placed via the app (c = true).

## Inputs / Expected Context
- a: Customer's first order (true/false)
- c: Order placed through the app (true/false)

## Workflow
1. Check if the order is a first order (a = true) and placed via the app (c = true).
2. If true, apply "Double points" promotion.
3. [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping" promotion]
4. If the above conditions are false, proceed to other conditions.

## Verification
Confirm the order is a first order and placed via the app (a and c = true) to ensure "Double points" is applied.

## Constraints / Guardrails
- Only applies to first orders placed via the app.
- Assumes a and c are correctly evaluated.
- Does not conflict with other promotions if conditions are mutually exclusive.

## Output
"Double points" promotion applied when the order is a first order and placed via the app.
