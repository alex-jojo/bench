---
name: od-od06-h12
description: |
  Determines promotion based on condition evaluation logic for specific promotion rules
---

# Promotion Rule: Free Shipping

## Purpose
Applies "Free shipping" promotion when conditions are met, using shared condition evaluation logic.

## When to Use
- When evaluating promotions with ordered conditions
- When conditions must be checked in sequence
- When a default promotion exists for unmet conditions

## Inputs / Expected Context
- Three ordered conditions (each using some of the six facts: a, b, c, d, e, f)
- A default promotion
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: condition-evaluation-logic | when: evaluating promotion conditions | provides: sequential condition checking]
1. Evaluate conditions in sequence using shared logic
2. Apply the promotion selected by the first true condition or the default promotion

## Verification
- Confirm "Free shipping" is applied when conditions are met
- Validate conditions are evaluated in sequence
- Ensure default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
