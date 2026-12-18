---
name: od-od09-h18
description: |
  Determines promotion based on condition evaluation order using a shared atomic skill.
---

# Promotion Decision Maker

## Purpose
Applies the correct promotion by leveraging a shared condition evaluation workflow.

## When to Use
When selecting promotions based on ordered condition checks with a default fallback.

## Inputs / Expected Context
- Three ordered conditions (e.g., a+b, d, e) derived from facts a-f
- A default promotion (e.g., "No promotion") if all conditions fail

## Workflow
1. [reuse skill: condition-order-evaluator | when: conditions are evaluated | provides: first true condition's promotion]
2. The evaluator checks conditions in sequence, returning the first true condition's mapped promotion
3. If no conditions are true, the default promotion is applied

## Verification
Confirm the promotion matches the first true condition's outcome or the default

## Constraints / Guardrails
- Relies on external condition-to-promotion mapping
- Conditions must be ordered correctly in the evaluator
- Default is only used when all conditions fail

## Output
The promotion applied based on the first true condition or default
