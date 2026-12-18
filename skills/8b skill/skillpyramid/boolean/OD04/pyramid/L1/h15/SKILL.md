---
name: od-od04-h15
description: |
  Evaluates promotion based on order conditions with delegated subtotal threshold check
---

# Promotion Evaluation with Subtotal Delegation

## Purpose
Determines applicable promotion by evaluating ordered conditions, delegating subtotal threshold checks to a specialized skill.

## When to Use
When assessing promotions based on order conditions (app placement, subtotal, weekend ordering) with a delegated subtotal evaluation.

## Inputs / Expected Context
- Order conditions: c (app), d (subtotal ≥ CNY 200), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check if [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: subtotal threshold check] returns true for d
2. If d is true, apply "Double points" promotion
3. Else, check if c (app) is true - if yes, apply "Double points"
4. Else, check if f (Saturday) is true - if yes, apply "CNY 20 off"
5. Else, default to "No promotion"

## Verification
- Confirm "Double points" applies when d is true
- Validate condition order prioritization (d > c > f)
- Ensure "No promotion" only when all conditions fail

## Constraints / Guardrails
- Delegates subtotal evaluation to specialized skill
- Maintains condition order priority (d > c > f)
- Assumes subtotal is calculated before discounts and shipping

## Output
Promotion label: "Double points" (priority d/c), "CNY 20 off" (f), or "No promotion" (default)
