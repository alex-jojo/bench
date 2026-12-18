---
name: od-od09-h15
description: |
  Analyzes order conditions to determine promotion by reusing a shared condition evaluator.
---

# Order Promotion Analyzer

## Purpose
Determines the applicable promotion by analyzing order conditions through a shared evaluation skill.

## When to Use
When assessing promotions based on customer order characteristics and condition priority, with facts a-f.

## Inputs / Expected Context
- Order facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand item), f (weekend)
- Three ordered conditions (e.g., a+b, d, e) mapped to promotions
- Default promotion (e.g., "No promotion")

## Workflow
1. [reuse skill: condition-order-evaluator | when: evaluating condition priority | provides: first true condition's promotion]
2. Use the evaluator's output to determine the final promotion
3. If "Free shipping" was submitted but ruled out, confirm it's overridden by earlier conditions (a/c)

## Verification
Confirm the promotion matches the first true condition's result from the evaluator, with "Free shipping" only valid if no earlier conditions apply.

## Constraints / Guardrails
- Relies on external rules mapping conditions to promotions via condition-order-evaluator
- Cannot override condition evaluation order enforced by the evaluator
- Requires explicit condition-to-promotion definitions in the evaluator

## Output
The promotion applied based on the first true condition or the default
