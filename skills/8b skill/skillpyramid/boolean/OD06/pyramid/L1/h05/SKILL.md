---
name: od-od06-h05
description: |
  Determines promotion based on ordered conditions using shared evaluation logic
---

# Promotion Decision Logic

## Purpose
Selects the appropriate promotion by evaluating ordered conditions through shared logic

## When to Use
- When conditions must be checked in sequence for promotion selection
- When using the shared condition evaluation workflow

## Inputs / Expected Context
- Three ordered conditions (using facts a, b, c, d, e, f exactly once)
- A default promotion
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions are evaluated in sequence | provides: first true condition promotion]

1. Evaluate conditions in specified order using shared logic
2. Apply promotion from first true condition
3. If no conditions are met, apply default promotion

## Verification
- Confirm shared logic is used for condition evaluation
- Validate promotion matches first true condition or default
- Ensure all six facts are used exactly once across conditions

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each fact (a, b, c, d, e, f) must appear exactly once
- Default promotion only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
