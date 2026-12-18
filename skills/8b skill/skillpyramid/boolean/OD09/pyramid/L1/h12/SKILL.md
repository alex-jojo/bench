---
name: od-od09-h12
description: |
  Determines promotion by delegating condition evaluation to a shared workflow, ensuring first true condition determines outcome.
---

# Promotion Decision Validator

## Purpose
Confirms promotion selection by leveraging a shared condition evaluation workflow, ensuring correct default application when all conditions fail.

## When to Use
When verifying promotion labels based on condition priority, with three ordered conditions and a default fallback.

## Inputs / Expected Context
- Three conditions (e.g., a+b, d, e) derived from facts a-f
- A default promotion (e.g., "No promotion") for when all conditions are false

## Workflow
[reuse skill: condition-order-evaluator | when: conditions a-f are evaluated in sequence | provides: first true condition's promotion]
1. Delegates condition evaluation to the shared workflow
2. Applies the first true condition's promotion
3. Uses default "No promotion" if all conditions are false

## Verification
Confirm promotion matches the first true condition's label or defaults to "No promotion" when all conditions fail.

## Constraints / Guardrails
- Relies on condition-order-evaluator for sequential condition checking
- Assumes proper condition selection from facts a-f
- Does not handle promotion-to-condition mapping itself

## Output
The promotion applied based on the first true condition or the default
