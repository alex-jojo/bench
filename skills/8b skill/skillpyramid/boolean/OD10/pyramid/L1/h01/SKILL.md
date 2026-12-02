---
name: od-od10-h01
description: |
  Determines promotion based on sequential condition evaluation and default fallback
---

# OD-od10-h01 Promotion Evaluation

## Purpose
Identify the applicable promotion by checking ordered conditions and applying the first true condition's reward, or default to "No promotion".

## When to Use
For orders where conditions are evaluated in sequence and the first true condition determines the promotion.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label
- A set of facts (a-f) relevant to the conditions

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: conditions are ordered | provides: sequential evaluation]
1. Evaluate the first condition in sequence
2. If true, apply the promotion associated with that condition
3. If false, proceed to the next condition
4. If all conditions are false, apply the default promotion

## Verification
- Confirm the first true condition's promotion is applied
- Validate "No promotion" is used when all conditions are false

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default
