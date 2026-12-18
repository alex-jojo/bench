---
name: od-od09-h04
description: |
  Determines promotion based on condition order evaluation using a shared atomic skill.
---

# Promotion Decision Maker

## Purpose
Selects the correct promotion by delegating condition evaluation to a shared atomic skill.

## When to Use
When determining promotions based on ordered conditions (a-f) with a default fallback.

## Inputs / Expected Context
- Conditions: (a AND b), f, (d OR e)
- Default promotion: "No promotion"
- Observation facts: a, b, f, d, e

## Workflow
1. [reuse skill: condition-order-evaluator | when: conditions are evaluated | provides: promotion based on first true condition]
2. Pass the three conditions and default promotion to the evaluator
3. Return the evaluator's selected promotion

## Verification
Confirm the evaluator returns "Double points" when (a AND b) is true, "CNY 20 off" when d is true, etc.

## Constraints / Guardrails
- Conditions must be in the exact order: (a AND b) → f → (d OR e)
- Requires the condition-order-evaluator skill to be available
- Does not handle promotion-to-condition mapping; assumes external rules

## Output
The promotion applied based on the first true condition or the default
