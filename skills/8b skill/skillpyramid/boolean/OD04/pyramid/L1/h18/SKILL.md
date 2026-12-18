---
name: od-od04-h18
description: |
  Determines promotion based on order conditions using delegated subtotal evaluation
---

# Promotion Decision for H18

## Purpose
Applies the correct promotion based on order conditions, delegating subtotal evaluation to a specialized skill.

## When to Use
When evaluating promotions for orders with all facts (a-f) false, triggering the default "No promotion".

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app placement), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: "Double points" eligibility]
2. Verify all six facts (a-f) are false:
   - a is false (not first order)
   - b is false (not member)
   - c is false (not app placement)
   - d is false (subtotal < 200)
   - e is false (no store-brand items)
   - f is false (not weekend)
3. Since none of the three conditions are satisfied, apply default promotion "No promotion".

## Verification
- Confirm "No promotion" is applied when all facts are false.
- Validate delegation of subtotal evaluation to check-subtotal-threshold.

## Constraints / Guardrails
- Only applies when all facts are explicitly false.
- Relies on check-subtotal-threshold for d condition evaluation.
- Assumes proper input validation for all facts.

## Output
Promotion label: "No promotion" when all facts (a-f) are false.
