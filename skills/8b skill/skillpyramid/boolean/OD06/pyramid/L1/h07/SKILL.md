---
name: od-od06-h07
description: |
  Determines promotion based on condition evaluation logic for specific scenarios
---

# Promotion Selection for App Orders on Weekends

## Purpose
Selects the appropriate promotion for orders placed through the app on weekends, using a shared condition evaluation framework.

## When to Use
- When evaluating promotions for app orders on Saturday or Sunday
- When conditions must be checked in sequence
- When a default promotion exists for unmet conditions

## Inputs / Expected Context
- Three ordered conditions: (c AND f), d, e
- Default promotion: "No promotion"
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions are evaluated in sequence | provides: promotion selection]

## Verification
- Confirm "Free shipping" is applied when (c AND f) is true
- Validate conditions are evaluated in the specified order
- Ensure "No promotion" is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
