---
name: od-od06-h03
description: |
  Determines promotion by evaluating ordered conditions using shared logic and applying "Free shipping" for store-brand items
---

# Promotion Decision for Store-Brand Items

## Purpose
Selects "Free shipping" promotion when store-brand item (e) is the first true condition, using shared condition evaluation logic.

## When to Use
- When evaluating promotions with ordered conditions
- When store-brand item (e) is a priority condition
- When conditions must be checked in sequence

## Inputs / Expected Context
- Three ordered conditions using facts a, b, c, d, e, f (each exactly once)
- A default promotion (e.g., "No promotion")
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating ordered conditions | provides: sequential condition checking]
2. If the first true condition is store-brand item (e), apply "Free shipping"
3. If e is false, use the promotion from the shared logic's result
4. If all conditions false, apply default promotion

## Verification
- Confirm "Free shipping" is applied when e is first true
- Validate conditions are evaluated in specified order
- Ensure default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each fact (a, b, c, d, e, f) must appear exactly once across conditions
- "Free shipping" is only applied when e is first true
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
