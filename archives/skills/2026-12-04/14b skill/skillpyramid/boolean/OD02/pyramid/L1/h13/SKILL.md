---
name: od-od02-h13
description: |
  Determine promotion based on ordered conditions with priority to Member/App status
---

# Evaluate Promotion Conditions in Priority Order

## Purpose
Select the correct promotion by evaluating conditions in a strict priority sequence: Member/App first, then subtotal threshold, then weekend order

## When to Use
When determining the applicable promotion for an order based on specific fact combinations

## Inputs / Expected Context
- Order facts (a-f) including membership status, order channel, subtotal, and order day
- Access to promotion evaluation rules and fact validation

## Workflow
1. Check if customer is a Member (b = true) and used the App (c = true)
   - If true, apply "Double points" promotion
2. [reuse skill: check-subtotal-for-cny20-off | when: subtotal check | provides: CNY 20 off eligibility]
   - If returns true, apply "CNY 20 off" promotion
3. Check if order was placed on Saturday/Sunday (f = true)
   - If true, apply "Free shipping" promotion
4. If all conditions fail, apply "No promotion" default

## Verification
Confirm the promotion selection follows the strict priority order: b/c > d > f. Validate that the reuse reference correctly delegates subtotal evaluation to the dedicated skill.

## Constraints / Guardrails
- Condition priority order must remain strictly as defined (b/c first, then d, then f)
- Does not override the default "No promotion" when all conditions fail
- Reuse reference must only be used for the specific subtotal check in Condition 2

## Output
Promotion label selected based on the first applicable condition in priority order
