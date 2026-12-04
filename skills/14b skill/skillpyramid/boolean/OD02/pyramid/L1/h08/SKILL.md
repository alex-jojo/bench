---
name: od-od02-h08
description: |
  **Skill for Instance H08** with reused subtotal check for "CNY 20 off" promotion
---

# Skill for Instance H08

## Purpose
Evaluate promotion eligibility for a specific order with reused logic for checking the "CNY 20 off" promotion threshold

## When to Use
When assessing promotions for an order with the following context:
- Customer is a member with no prior orders (facts a and b)
- Order placed on Saturday (fact f)
- Includes a store-brand item (fact e)
- Subtotal is CNY 86 (fact d is false)
- Order placed via website (fact c is false)

## Inputs / Expected Context
- Order facts: a, b, c, d, e, f
- [reuse skill: check-subtotal-for-cny20-off | when: validating merchandise subtotal ≥ CNY 200 | provides: boolean for d threshold check]

## Workflow
1. Evaluate conditions in sequence:
   - Condition 1: Check if (c AND e) → false (c is false)
   - Condition 2: Check if [reuse skill: check-subtotal-for-cny20-off | when: validating merchandise subtotal ≥ CNY 200 | provides: boolean for d threshold check] AND f → false (d is false)
   - Condition 3: Check if (a AND b AND c) → false (c is false)
2. If all conditions false, apply default "No promotion"

## Verification
Confirm:
- Reuse reference correctly evaluates d threshold
- Conditions are evaluated in order with first true condition applied
- Default "No promotion" applies when all conditions false

## Constraints / Guardrails
- Only applies to the specific order context described
- Reuse reference must be evaluated before combining with other facts (like f)
- Does not consider untested condition combinations involving d

## Output
Final promotion label ("No promotion" in this case) based on condition evaluation
