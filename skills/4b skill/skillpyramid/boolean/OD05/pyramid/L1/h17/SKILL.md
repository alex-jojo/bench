---
name: OD-od05-h17
description: |
  Applies "Double points" promotion when customer is a Member and placed order via app, with prioritization of "Free shipping" for weekend orders.
---

# OD-od05-h17: Double Points for Members via App

## Purpose
Applies "Double points" promotion for Members placing orders through the app, with fallback to "Free shipping" for weekend orders.

## When to Use
When the customer is a Member (b = true), placed order via app (c = true), and order day is not Saturday/Sunday (f = false). If order is placed on weekend (f = true), "Free shipping" takes precedence.

## Inputs / Expected Context
- a: First order (false)
- b: Membership status (true)
- c: Order via app (true)
- e: Store-brand item (false)
- f: Order day (Saturday/Sunday, true/false)
- d: Subtotal ≥ CNY 200 (false)

## Workflow
1. [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping"]  
   Check if order is placed on weekend (f = true). If true, apply "Free shipping".
2. If not, check if customer is a Member (b = true) and placed via app (c = true). If true, apply "Double points".
3. If neither condition applies, evaluate remaining conditions (e and d) in order.

## Verification
Confirm "Free shipping" is applied when f = true, and "Double points" is applied when b = true and c = true, with no conflicts.

## Constraints / Guardrails
- "Free shipping" takes priority over "Double points" for weekend orders.
- Only applies to valid order conditions (a, b, c, d, e, f).
- Assumes f is correctly evaluated as true for weekends.

## Output
"Double points" promotion applied when customer is a Member and placed via app, unless order is on weekend (f = true), in which case "Free shipping" is applied.
