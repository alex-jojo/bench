---
name: od-od02-h14
description: |
  Provisional Skill for Instance H14 with reused subtotal check
---

# Provisional Skill for Instance H14

## Purpose
Determine the correct promotion based on order facts, reusing the subtotal check for "CNY 20 off" eligibility

## When to Use
When evaluating promotion eligibility for orders with store-brand items and specific subtotal thresholds

## Inputs / Expected Context
- Merchandise subtotal amount (before discounts and shipping)
- Presence of store-brand item (fact e)
- Promotion evaluation context with access to facts d and e

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: evaluating promotion | provides: subtotal ≥ CNY 200 check]
2. If the subtotal check returns true AND the order includes a store-brand item (fact e), apply "Double points" promotion
3. If the subtotal check returns false, proceed to evaluate other conditions in order
4. For future cases where d and e are true, apply "Double points" unless a higher-priority condition is met

## Verification
Confirm the reused subtotal check matches the order data and the promotion application aligns with the combined d+e rule

## Constraints / Guardrails
- Only applies to orders with store-brand items when combined with the subtotal check
- Depends on accurate implementation of the reused subtotal validation
- Does not consider other factors like membership status or order channel

## Output
Promotion label ("Double points" or fallback to other conditions) based on evaluated facts
