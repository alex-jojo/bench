---
name: od-od10-h18
description: |
  Handles promotion selection when all conditions evaluate to false by reusing the sequential condition evaluation process
---

# Skill for Instance H18

## Purpose
Determine the applicable promotion when all three conditions fail, applying the default "No promotion" label using a shared condition evaluation mechanism.

## When to Use
When evaluating promotion eligibility for an order where all specified conditions are false, leveraging a shared condition evaluation mechanism.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label ("No promotion")
- A set of facts (a-f) relevant to the conditions

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: conditions need sequential evaluation | provides: first true condition's promotion]
1. Evaluate the first condition in sequence using the shared condition evaluation process
2. If all conditions are false, apply the default promotion "No promotion"
3. Document that individual true facts (e.g., `c` or `e`) are insufficient for promotion eligibility

## Verification
- Confirm "No promotion" is applied when all conditions are false
- Validate that the shared condition evaluation process is correctly referenced

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Default must be specified for all condition combinations
- Single true facts (like `c` or `e`) do not guarantee promotion eligibility

## Output
The promotion label determined by the first true condition or the default
