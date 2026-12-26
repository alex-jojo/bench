---
name: OD-od11-h14
description: |
  Instance-specific promotion evaluation with fixed contextual constraints
---

# Instance-Specific Promotion Evaluation for H14

## Purpose
Delegate promotion selection to the shared evaluation skill while enforcing instance-specific constraints on input facts.

## When to Use
When evaluating an order with facts a, b, c, d, e all true and f explicitly false (weekday order), requiring verification of "No promotion" outcome.

## Inputs / Expected Context
- Six boolean facts: a (true), b (true), c (true), d (true), e (true), f (false)
- [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]

## Workflow
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]
2. Validate the returned promotion matches "No promotion" based on the fixed condition order and f=false constraint

## Verification
Confirm the shared evaluation skill returns "No promotion" when f is false, even with a, b, c, d, e all true

## Constraints / Guardrails
- Must maintain f=false in input context
- Cannot modify the shared evaluation logic
- Must verify alignment with known example outcome

## Output
"Verification confirmation" that the shared promotion evaluation skill correctly returns "No promotion" for this specific fact combination
