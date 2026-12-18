---
name: od-od10-h18
description: |
  Determines promotion based on ordered condition checks, defaulting to "No promotion" when no conditions are met.
---

# Order Promotion Decision

## Purpose
Evaluate promotion eligibility by sequentially checking order conditions and applying the first matching promotion.

## When to Use
- For orders with conditional promotions based on customer history, subtotal, and product types
- When promotions require strict condition ordering
- When default behavior is needed for unmatched cases

## Inputs / Expected Context
- Order history (a)
- Membership status (b)
- App placement (c)
- Subtotal (d)
- Store-brand items (e)
- Order day (f)
- Default promotion ("No promotion")

## Workflow
[reuse skill: sequential-condition-evaluator | when: "Evaluate promotion conditions" | provides: "Ordered condition promotion logic"]
1. Check if (a AND b) → apply "Double points"
2. Else check if (c AND d) → apply "CNY 20 off"
3. Else check if (e AND f) → apply "Free shipping"
4. Default to "No promotion" if all conditions fail

## Verification
- Confirm promotion matches first true condition
- Validate default applies when all conditions are false
- Ensure conditions are evaluated in stated order

## Constraints / Guardrails
- Conditions must use distinct facts (a-f)
- Cannot handle overlapping condition logic
- Requires explicit default promotion specification

## Output
Promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion")
