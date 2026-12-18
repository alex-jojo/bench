---
name: od-od11-h17
description: |
  Applies "CNY 20 off" promotion when condition d (subtotal ≥200) is the first true condition in the evaluation sequence
---

# Promotion Application for Subtotal ≥200

## Purpose
Applies the "CNY 20 off" promotion when the merchandise subtotal meets the minimum requirement and is the first true condition in the evaluation sequence.

## When to Use
When evaluating promotions and condition d (subtotal ≥200) is the first true condition in the ordered check.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: first true condition]
2. If the first true condition is d, apply "CNY 20 off" promotion
3. If no conditions are met, default to "No promotion"

## Verification
Confirm that "CNY 20 off" is applied when d is the first true condition, and "No promotion" is used when all conditions are false.

## Constraints / Guardrails
- Only applies to condition d (subtotal ≥200)
- Relies on correct evaluation order from condition-evaluation-logic
- Does not handle other promotions like "Double points" or "Free shipping"

## Output
The promotion label "CNY 20 off" when condition d is the first true condition, or "No promotion" as default
