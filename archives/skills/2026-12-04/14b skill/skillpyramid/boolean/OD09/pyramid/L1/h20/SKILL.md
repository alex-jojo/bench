---
name: OD-od09-h20
description: |
  **Skill for Instance H20** with promotion evaluation delegation
---

# Skill for Instance H20

## Purpose
Determine the correct promotion for an order with all six facts (a-f) true by reusing standardized evaluation logic.

## When to Use
When all six order facts (a-f) are true and the promotion selection needs to follow the priority hierarchy.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)
- All six facts are true in this instance

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: all facts a-f known | provides: promotion selection]
2. Confirm the reused evaluation returns "Double points" as the correct promotion for this case

## Verification
Validate that the reused skill correctly applies the priority sequence and returns "Double points" when a AND b are true.

## Constraints / Guardrails
- Must ensure all six facts are true before invoking the promotion evaluation
- Cannot override the standardized evaluation logic

## Output
The selected promotion "Double points" as determined by the reused evaluation skill
