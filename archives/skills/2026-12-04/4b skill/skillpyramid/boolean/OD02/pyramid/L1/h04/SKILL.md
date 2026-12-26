---
name: OD-od02-h04
description: |
  Applies "No promotion" when none of the three conditions are met, delegating condition evaluation to a shared skill.
---

# OD-od02-h04: No Promotion on Failed Conditions

## Purpose
Applies the default "No promotion" when none of the three conditions are satisfied, leveraging a shared condition evaluation skill.

## When to Use
When all six facts (a-f) are false and no promotion rules apply.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Condition-based-promotion-assignment skill for rule evaluation

## Workflow
[reuse skill: condition-based-promotion-assignment | when: all six facts are false | provides: promotion decision]
Apply the result from the shared skill, which defaults to "No promotion" when no conditions are met.

## Verification
- Confirm all six facts are false
- Validate the shared skill returns "No promotion" as expected
- Ensure the promotion aligns with the default rule

## Constraints / Guardrails
- Only applies when all conditions are false
- Depends on the shared skill's correct implementation
- "No promotion" is the only valid outcome in this scenario

## Output
The promotion applied based on condition evaluation: "No promotion"
