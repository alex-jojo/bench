---
name: od-od02-h17
description: |
  Determines promotion when store-brand item (e) is true by reusing condition evaluation logic
---

# Store-Brand Item Promotion Check

## Purpose
Identifies promotions when an order includes a store-brand item (e) by leveraging shared condition evaluation logic.

## When to Use
When evaluating promotions for orders containing store-brand items, prioritizing e over default options.

## Inputs / Expected Context
- e: Store-brand item inclusion
- All six facts (a, b, c, d, e, f) for complete evaluation

## Workflow
1. [reuse skill: condition-evaluation-order | when: (any) | provides: ordered condition check]
2. Retrieve the first true condition from the evaluation result
3. If the first true condition is e, apply promotion associated with e (e.g., "Double points")
4. If the first true condition is not e, defer to default "No promotion"

## Verification
Ensure the shared condition evaluation correctly identifies e as the first true condition and promotion logic aligns with condition mapping.

## Constraints / Guardrails
- Relies on condition-evaluation-order for priority enforcement
- Requires all facts for accurate evaluation
- Only applies promotion when e is the first true condition
- Does not handle promotion logic for other conditions
