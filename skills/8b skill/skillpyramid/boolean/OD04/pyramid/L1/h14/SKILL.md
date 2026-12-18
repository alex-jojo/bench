---
name: od-od04-h14
description: |
  Evaluates promotion based on order conditions with delegation to subtotal threshold check
---

# Promotion Evaluation with Subtotal Delegation

## Purpose
Applies the correct promotion based on ordered conditions, delegating subtotal threshold evaluation to a specialized skill.

## When to Use
When determining promotions based on three ordered conditions and a default, with a specific need to evaluate subtotal thresholds.

## Inputs / Expected Context
- Three ordered conditions (a, b, c, d, e, f) with exactly three used per instance
- Default promotion option ("No promotion")
- Order subtotal amount for threshold evaluation

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: subtotal ≥ CNY 200 check]
2. If condition d is met, apply "Double points" promotion
3. If d is not met, evaluate remaining conditions in order
4. If all conditions fail, apply default "No promotion"

## Verification
- Confirm "Double points" applies when subtotal ≥ CNY 200
- Validate condition order prioritization
- Ensure proper delegation of subtotal evaluation

## Constraints / Guardrails
- Only handles promotion logic; subtotal evaluation is delegated
- Maintains original condition evaluation order
- Assumes check-subtotal-threshold handles numeric validation

## Output
Promotion label: "Double points" if condition d met, otherwise evaluates remaining conditions or defaults
