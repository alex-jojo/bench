---
name: od-od02-h09
description: |
  Apply "Double points" promotion when order is placed through the app
---

# Apply Double Points Promotion for App Orders

## Purpose
Determine if the "Double points" promotion applies based on the order channel (app) and validate subtotal threshold when needed

## When to Use
When evaluating promotion eligibility for orders placed through the app (c = true) and needing to check subtotal threshold for other conditions

## Inputs / Expected Context
- Order channel status (c = true/false)
- Merchandise subtotal amount (for potential d = true checks)
- Promotion evaluation context with access to facts d and e

## Workflow
1. Check if order was placed through the app (c = true)
   - If true, apply "Double points" promotion directly
2. If evaluating alternative conditions (d or e):
   - [reuse skill: check-subtotal-for-cny20-off | when: subtotal ≥ CNY 200 | provides: CNY 20 off eligibility]
   - Use returned boolean to determine if d = true

## Verification
Confirm "Double points" is applied when c = true and verify subtotal validation matches check-subtotal-for-cny20-off results when evaluating d

## Constraints / Guardrails
- Prioritizes "Double points" when c = true unless higher-priority conditions (d or e) are explicitly defined to override
- Only uses check-subtotal-for-cny20-off when evaluating alternative conditions, not for the primary c = true trigger

## Output
Promotion label "Double points" when applicable, or boolean result from subtotal validation when checking d
