---
name: od-od06-h14
description: |
  Applies promotion rules based on store-brand item presence using shared condition evaluation logic
---

# Store-Brand Item Promotion Rule

## Purpose
Determines promotion for orders containing store-brand items by leveraging shared condition evaluation logic.

## When to Use
- When evaluating promotions for orders with store-brand items (fact e)
- When conditions must be checked in sequence against the six facts (a, b, c, d, e, f)
- When a default promotion exists for unmet conditions

## Inputs / Expected Context
- Three ordered conditions using facts a, b, c, d, e, f (each used exactly once)
- A default promotion ("No promotion")
- Observation that fact e is true (store-brand item present)

## Workflow
[reuse skill: condition-evaluation-logic | when: e is true | provides: promotion selection]

## Verification
- Confirm promotion is selected via shared condition evaluation logic
- Validate that conditions are evaluated in sequence
- Ensure "No promotion" is only used when all conditions are false

## Constraints / Guardrails
- Conditions must follow the specified order
- Fact e must be included in conditions
- Default promotion is "No promotion"
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or "No promotion" as default
