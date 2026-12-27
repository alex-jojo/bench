---
name: OD-od05-h20
description: |
  Determines the correct promotion based on order conditions, delegating weekend-related checks to a dedicated skill.
---

# OD-od05-h20

## Purpose
Applies the appropriate promotion based on order conditions, using a dedicated skill for weekend-related promotions.

## When to Use
When evaluating order conditions to determine the applicable promotion, particularly for weekend placements.

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (Member/Regular)
- c: Order placed via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Order includes store-brand item (true/false)
- f: Order placed on Saturday/Sunday (true/false)

## Workflow
1. Check if the order is placed on Saturday or Sunday (f = true).
2. [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping" promotion]
3. If not, evaluate the next condition (e.g., store-brand item + Saturday).
4. If no conditions apply, default to "No promotion".

## Verification
Confirm the order day (f) and other condition values to ensure correct promotion application.

## Constraints / Guardrails
- Only applies "Free shipping" for weekend orders; does not conflict with other promotions.
- Assumes f is correctly evaluated as true for weekends.
- Follows the order of conditions as defined in the task rules.

## Output
Applies "Free shipping" for weekend orders, or resolves to other promotions based on subsequent conditions.
