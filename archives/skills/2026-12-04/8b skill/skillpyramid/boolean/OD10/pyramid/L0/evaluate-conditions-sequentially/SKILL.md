---
name: evaluate-conditions-sequentially
description: |
  Reusable condition evaluation process for promotion selection
---

# Evaluate Conditions Sequentially

## Purpose
Determine the applicable promotion by evaluating conditions in a specified order and applying the first true condition's promotion.

## When to Use
When selecting a promotion based on a set of ordered conditions and a default fallback.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label
- A set of facts (a-f) relevant to the conditions

## Workflow
1. Evaluate the first condition in sequence
2. If true, apply the promotion associated with that condition
3. If false, proceed to the next condition
4. If all conditions are false, apply the default promotion

## Verification
- Confirm the first true condition's promotion is applied
- Validate the default is used when all conditions are false

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default

[reuse skill: evaluate-conditions-sequentially | when: conditions require sequential evaluation | provides: ordered promotion selection]
