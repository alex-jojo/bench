---
name: od-od05-h07
description: |
  Applies promotion based on customer order conditions, with reuse of free shipping logic for weekend orders.
---

# OD-OD05-H07

## Purpose
Applies promotion based on customer order conditions, with reuse of free shipping logic for weekend orders.

## When to Use
When the customer is not a first-order customer, not a member, did not place the order via the app, has a subtotal ≥200, does not include a store-brand item, and the order was placed on a weekday.

## Inputs / Expected Context
- a: Customer is first-order customer (true/false)
- b: Customer is member (true/false)
- c: Order placed via app (true/false)
- d: Subtotal ≥200 (true/false)
- e: Order includes store-brand item (true/false)
- f: Order placed on weekend (true/false)

## Workflow
1. Check if a is true. If true, apply "Double points".
2. Check if b is true. If true, apply "CNY 20 off".
3. [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping"]
4. If none of the above conditions are true, apply "No promotion".

## Verification
Confirm the order conditions (a, b, c, d, e, f) and ensure the reuse reference correctly triggers "Free shipping" when f is true.

## Constraints / Guardrails
- Only applies "Free shipping" when f is true (weekend).
- Assumes f is correctly evaluated as true for weekend orders.
- Does not conflict with other promotions when applicable.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order conditions.
