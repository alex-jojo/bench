---
name: od-od06-h02
description: |
  Determines promotion based on ordered conditions using shared evaluation logic
---

# Promotion Decision Logic

## Purpose
Selects the applicable promotion by evaluating conditions in sequence using shared logic. This skill retains specific promotion rules while delegating condition evaluation to a reusable component.

## When to Use
- When determining promotions with ordered condition checks
- When conditions must be evaluated sequentially
- When a default promotion exists for unmet conditions

## Inputs / Expected Context
- Three ordered conditions using facts a, b, c, d, e, f (each exactly once)
- A default promotion ("No promotion")
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: condition-evaluation-logic | when: "Evaluate promotion conditions" | provides: "Sequential condition checking"]

## Verification
- Confirm the first true condition's promotion is applied
- Validate that conditions are evaluated in the specified order
- Ensure the default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
