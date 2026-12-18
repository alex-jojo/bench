---
name: od-od04-h13
description: |
  Evaluates promotion eligibility based on order conditions with delegated subtotal threshold check
---

# Promotion Evaluation with Subtotal Delegation

## Purpose
Determines applicable promotion by evaluating order conditions in sequence, delegating subtotal threshold checks to a specialized skill.

## When to Use
When assessing promotions based on order conditions (a, d, e) with a dedicated subtotal evaluation.

## Inputs / Expected Context
- Order conditions: a (first order), d (subtotal ≥ CNY 200), e (store-brand item)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check if order includes store-brand item (**e**) 
   - If true, apply "CNY 20 off" promotion
2. If **e** is false, evaluate subtotal threshold via delegated skill
   - [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: subtotal ≥ CNY 200 verification]
3. If subtotal ≥ CNY 200, apply "Double points" promotion
4. If subtotal < CNY 200, check if order is first order (**a**) 
   - If true, apply "Free shipping" promotion
   - If false, default to "No promotion"

## Verification
- Confirm "CNY 20 off" applies when store-brand item is present
- Validate "Double points" via delegated subtotal check
- Ensure "Free shipping" for first orders when other conditions fail

## Constraints / Guardrails
- Relies on check-subtotal-threshold for numeric validation
- Only evaluates conditions a, d, e in sequence
- Assumes subtotal is calculated before discounts and shipping

## Output
Promotion label based on first true condition: "CNY 20 off", "Double points", "Free shipping", or "No promotion"
