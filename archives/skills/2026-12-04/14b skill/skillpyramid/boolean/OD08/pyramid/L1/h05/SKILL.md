---
name: od-od08-h05
description: |
  **Instance-specific promotion logic for H05**
---

# Instance-Specific Promotion Logic for H05

## Purpose
Determine the correct promotion for instance H05 by evaluating its specific conditions using the shared evaluation logic.

## When to Use
When processing an order for instance H05 with known facts (a: first order, c: app order) and unknown condition details for secondary/tertiary rules.

## Inputs / Expected Context
- Boolean facts: a (true), b (false), c (true), d (false), e (false), f (false)
- Three ordered conditions:
  1. a AND c
  2. [Condition 2 details unknown]
  3. [Condition 3 details unknown]
- Default promotion: "No promotion"

## Workflow
1. Prepare the six boolean facts and three ordered conditions specific to instance H05.
2. [reuse skill: evaluate-conditions-and-apply-promotion | when: promotion evaluation | provides: promotion label]
   - Pass the facts, conditions, and default to the shared evaluation logic.
3. Return the resulting promotion label from the shared evaluation.

## Verification
Confirm that "CNY 20 off" is applied when a AND c are true, and that the shared evaluation logic correctly handles fallback to default if all conditions fail.

## Constraints / Guardrails
- Must ensure the three conditions use all six facts without overlap.
- Secondary/tertiary condition details remain unspecified but must be defined in production.

## Output
The applied promotion label ("CNY 20 off" for this instance under observed conditions).
