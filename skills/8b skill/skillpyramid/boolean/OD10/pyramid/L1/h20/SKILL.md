---
name: od10-h20
description: |
  Apply promotion based on sequential condition evaluation using shared logic
---

# Apply Promotion Based on Conditions

## Purpose
Select the applicable promotion by evaluating ordered conditions and applying the first true condition's label, or the default if none are met.

## When to Use
When determining promotions based on a set of ordered conditions and a default fallback, using the shared condition evaluation process.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label
- A set of facts (a-f) relevant to the conditions

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are ordered and need sequential evaluation | provides: first true condition's promotion or default]
2. Pass the three conditions and default label to the shared evaluation process
3. Return the determined promotion label

## Verification
- Confirm the first true condition's promotion is applied
- Validate the default is used when all conditions are false

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default
