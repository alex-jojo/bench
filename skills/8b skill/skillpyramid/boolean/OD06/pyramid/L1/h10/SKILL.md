---
name: od-od06-h10
description: |
  Determines promotion based on ordered conditions using shared evaluation logic
---

# Promotion Decision for First Order Members

## Purpose
Selects the appropriate promotion for a first-time member order using shared condition evaluation logic.

## When to Use
- When evaluating promotions for orders meeting facts a (first order), b (member), c (app), and f (Saturday)
- When conditions must be checked in sequence with a default fallback

## Inputs / Expected Context
- Three ordered conditions using facts a, b, c, d, e, f exactly once
- Default promotion "No promotion"
- Fact values: a=true, b=true, c=true, f=true, d=false, e=false

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions are evaluated | provides: first true condition promotion]
1. Evaluate conditions in sequence using the shared condition evaluation logic
2. The first true condition determines the promotion
3. If all conditions are false, apply the default "No promotion"

## Verification
- Confirm the shared logic selects the correct promotion based on the first true condition
- Validate that conditions are evaluated in the specified order
- Ensure the default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or "No promotion" as default
