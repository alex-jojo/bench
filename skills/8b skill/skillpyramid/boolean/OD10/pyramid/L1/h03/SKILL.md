---
name: od-od10-h03
description: |
  Applies "CNY 20 off" promotion when store-brand item (e) and subtotal ≥ CNY 200 (d) are true, using sequential condition evaluation
---

# Store-Brand Subtotal Promotion

## Purpose
Apply "CNY 20 off" promotion when an order includes a store-brand item and meets the subtotal threshold, using ordered condition evaluation.

## When to Use
- When an order contains a store-brand item (e)
- When the subtotal meets the CNY 200 threshold (d)
- When conditions must be evaluated in a specified sequence

## Inputs / Expected Context
- Order facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: evaluating promotion conditions | provides: ordered condition check]
2. Conditions: 
   - First: (d and e) → "CNY 20 off"
   - Second: f → "Free shipping"
   - Third: (a and b) → "Double points"
3. Default: "No promotion"
4. Apply promotion from first true condition

## Verification
- Confirm "CNY 20 off" is applied when (d and e) are true
- Validate other conditions (f, a+b) are checked only if prior conditions fail
- Ensure default applies when all conditions are false

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must use distinct facts
- Cannot handle overlapping fact usage
- Requires explicit default promotion specification

## Output
Promotion label determined by sequential condition evaluation
