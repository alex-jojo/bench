---
name: od-od10-h11
description: |
  Determines promotion for instance H11 using sequential condition evaluation with reused atomic skill
---

# Promotion Determination for Instance H11

## Purpose
Identify the correct promotion for an order based on specific condition checks, using a shared condition evaluation skill.

## When to Use
- When evaluating promotions for orders with specific condition combinations
- When conditions must be checked in a defined order
- When the default promotion is "No promotion"

## Inputs / Expected Context
- Order facts: a (prior orders 0), b (membership), d (subtotal ≥200), e (store-brand item)
- Promotion options: "CNY 20 off", "Free shipping", "Double points", "No promotion"

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions are evaluated | provides: promotion based on first true condition]
   - Conditions: 
     1. d (subtotal ≥200) → "CNY 20 off"
     2. e (store-brand item) → "Free shipping"
     3. c (placed through app) → "Double points"
   - Default: "No promotion"
2. Apply the promotion from the first true condition

## Verification
- Confirm "Double points" is excluded based on feedback
- Validate "CNY 20 off" or "Free shipping" is selected based on condition order
- Ensure default is only used if all conditions fail

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition uses distinct facts (a-f)
- Default must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
