---
name: promotion-evaluation-logic
description: |
  Evaluate three ordered conditions sequentially to apply the first matching promotion, defaulting to "No promotion" if none apply
---

# Promotion Evaluation Logic

## Purpose
Define the core process for determining which promotion applies based on ordered condition checks

## When to Use
When assessing customer orders for applicable promotions using structured condition evaluation

## Inputs / Expected Context
- Customer order facts (a-f) with defined truth values
- Three predefined conditions mapped to promotions
- Default promotion rule

## Workflow
1. Evaluate the first condition using its specific fact combination
2. If true, apply the associated promotion and stop evaluation
3. If false, evaluate the second condition using its fact combination
4. If true, apply the associated promotion and stop evaluation
5. If false, evaluate the third condition using its fact combination
6. If true, apply the associated promotion and stop evaluation
7. If all conditions are false, apply the default "No promotion"

## Verification
Confirm the first true condition was applied correctly, ensuring no higher-priority conditions were overlooked and the default was only used when all conditions failed

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- No condition evaluation should occur after a true condition is found
- Default promotion should only be applied when all three conditions are explicitly false
- Each condition must have a unique, non-overlapping fact combination

## Output
Determined promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on condition evaluation sequence
