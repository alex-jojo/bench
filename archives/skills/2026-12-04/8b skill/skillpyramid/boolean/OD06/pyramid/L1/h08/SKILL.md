---
name: od-od06-h08
description: |
  Applies promotion based on shared condition evaluation logic with default fallback
---

# Promotion Application

## Purpose
Selects the appropriate promotion using shared condition evaluation logic with a default fallback.

## When to Use
- When applying promotions based on ordered conditions
- When a default promotion is needed for unmet conditions

## Inputs / Expected Context
- Three ordered conditions using facts a, b, c, d, e, f exactly once
- A default promotion ("No promotion")
- The six facts (a, b, c, d, e, f) from the order

## Workflow
[reuse skill: condition-evaluation-logic | when: evaluating promotion conditions | provides: sequential condition checking]
1. Evaluate the first condition in sequence
2. If true, apply the associated promotion and stop evaluation
3. If false, proceed to the next condition
4. If all conditions are false, apply the default promotion "No promotion"

## Verification
- Confirm the first true condition's promotion is applied
- Validate that conditions are evaluated in the specified order
- Ensure "No promotion" is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
