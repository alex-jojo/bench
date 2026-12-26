---
name: od-od11-h18
description: |
  Applies "Double points" promotion when order is placed via app (c) and includes store-brand item (e), prioritizing these conditions over subtotal/day combinations.
---

# Order Promotion Evaluation (H18)

## Purpose
Applies "Double points" promotion when order is placed via app (c) and includes store-brand item (e), prioritizing these conditions over subtotal/day combinations.

## When to Use
- Orders placed via app (c)
- Orders containing store-brand items (e)
- Subtotal ≥ CNY 200 (d) is secondary to app/store-brand combination

## Inputs / Expected Context
- Observations: c (app), e (store-brand), d (subtotal ≥200)
- Condition order: c AND e > d AND f > other combinations
- Promotion mapping: c AND e → "Double points"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: c AND e | provides: promotion selection]
2. Validate feedback confirms "Double points" over "No promotion"
3. Reject alternative mappings like d AND f until tested

## Verification
- Confirm "Double points" is selected when c AND e are true
- Ensure "No promotion" is excluded for this condition combination
- Check condition order prioritizes app/store-brand over subtotal/day

## Constraints / Guardrails
- Only applies to app/store-brand combinations
- Cannot override verified feedback
- Subtotal/day conditions are secondary

## Output
"Double points" promotion label
