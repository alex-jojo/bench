---
name: od-od02-h01
description: |
  Apply "CNY 20 off" promotion based on merchandise subtotal threshold
---

# Apply CNY 20 Off Promotion via Subtotal Check

## Purpose
Trigger "CNY 20 off" promotion when merchandise subtotal meets CNY 200 threshold, delegating the check to a reusable validation skill

## When to Use
When evaluating promotion eligibility for orders where the "CNY 20 off" promotion may apply based on fact d

## Inputs / Expected Context
- Order data containing merchandise subtotal (before discounts and shipping)
- Promotion evaluation context with access to fact d

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: evaluating "CNY 20 off" eligibility | provides: boolean indicating subtotal ≥ CNY 200]
2. If the reusable check returns true, apply "CNY 20 off" promotion
3. If false, proceed to evaluate subsequent conditions

## Verification
Confirm the reusable skill's output matches the expected subtotal threshold result and that the promotion application aligns with the validation outcome

## Constraints / Guardrails
- Only applies to "CNY 20 off" promotion
- Relies entirely on the check-subtotal-for-cny20-off skill for validation logic
- Does not consider other factors like membership status or order channel

## Output
Promotion application decision based on subtotal threshold validation
