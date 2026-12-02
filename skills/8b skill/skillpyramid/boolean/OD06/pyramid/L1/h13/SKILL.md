---
name: od-od06-h13
description: |
  Determines promotion based on ordered conditions using the shared condition-evaluation-logic
---

# OD-od06-h13

## Purpose
Selects the applicable promotion based on ordered conditions using the shared condition-evaluation-logic.

## When to Use
- When evaluating promotions with ordered conditions
- When conditions must be checked in sequence
- When a default promotion exists for unmet conditions

## Inputs / Expected Context
- Three ordered conditions (each using some of the six facts: a, b, c, d, e, f)
- A default promotion
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
1. [reuse skill: condition-evaluation-logic | when: a AND c, d AND b, e OR f | provides: promotion selection]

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
