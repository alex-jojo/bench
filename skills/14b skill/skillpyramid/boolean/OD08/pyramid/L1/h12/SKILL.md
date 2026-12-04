---
name: od-od08-h12
description: |
  Skill for Future Cases with Condition Evaluation
---

# Skill for Future Cases

## Purpose
Determine the correct promotion for orders with store-brand items and weekend placements by leveraging shared condition evaluation logic.

## When to Use
When processing orders that include store-brand items (`e = true`) and weekend placements (`f = true`), with other facts (`a`, `b`, `c`, `d`) being false.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions (specific to this skill's logic)
- Default promotion label ("No promotion")

## Workflow
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: promotion determination | provides: promotion label]
   - Pass the six facts (a-f), three ordered conditions, and default promotion label to the shared evaluation logic.
   - The evaluation will apply the first true condition or default if none apply.

## Verification
Confirm the promotion label matches the first true condition involving `e` (store-brand item) or `f` (weekend order), avoiding "Double points" for non-member or non-app orders.

## Constraints / Guardrails
- Ensure all six facts are consumed exactly once across conditions.
- Prioritize promotions tied to `e` or `f` when both are true.
- Avoid "Double points" for non-members or orders without app usage.

## Output
The applied promotion label ("CNY 20 off", "Free shipping", or "No promotion").
