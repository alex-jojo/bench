---
name: OD-od11-h15
description: |
  Evaluate promotion eligibility with store-brand item dependency
---

# Evaluate Promotion Eligibility with Store-Brand Item Check

## Purpose
Determine if any promotion applies by checking store-brand item presence and delegating subtotal validation to shared skill

## When to Use
When assessing promotion eligibility for orders with no store-brand items (e = false) but meeting other criteria

## Inputs / Expected Context
- Order facts (a, b, c, d, e, f)
- Merchandise subtotal value (d)

## Workflow
1. Check if order contains store-brand item (e)
   - If false, immediately return "No promotion"
2. If e is true, evaluate conditions in order:
   a. Check if merchandise subtotal meets CNY 200 threshold [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating promotion conditions | provides: boolean result for d ≥ CNY 200]
   b. Verify other required conditions (a, b, c, f)
   c. Apply first matching promotion condition
3. If all conditions fail, return "No promotion"

## Verification
Confirm e is checked first and subtotal validation uses the shared skill correctly

## Constraints / Guardrails
- e must be explicitly checked before any other conditions
- Subtotal validation must use the shared skill for consistency
- Default to "No promotion" if all conditions fail

## Output
Promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion")
