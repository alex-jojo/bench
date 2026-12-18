---
name: od-od09-h11
description: |
  Determines promotion based on condition evaluation order using a shared workflow.
---

# Promotion Decision Maker

## Purpose
Applies the correct promotion by leveraging a shared condition evaluation workflow.

## When to Use
When resolving promotions based on ordered conditions (a-f) with a defined priority sequence.

## Inputs / Expected Context
- Three ordered conditions (e.g., a+b, d, e) derived from facts a-f
- A default promotion (e.g., "No promotion") if all conditions are false

## Workflow
1. [reuse skill: condition-order-evaluator | when: evaluating promotion conditions | provides: prioritized condition checking]
2. Use the evaluator's output to select the promotion, which contains the first true condition's result
3. If no conditions are met, fallback to the specified default promotion

## Verification
Confirm promotion selection matches the first true condition's outcome from the evaluator.

## Constraints / Guardrails
- Relies on external condition-order-evaluator for priority logic
- Requires proper condition mapping in the evaluator's configuration
- Default promotion only applies when all conditions are false

## Output
The promotion applied based on the first true condition or the default
