---
name: od-od11-h03
description: |
  Determines promotion for regular customers using shared condition evaluation logic
---

# Promotion Decision for Regular Customer

## Purpose
Applies the correct promotion to a regular customer order by leveraging shared condition evaluation logic.

## When to Use
When handling orders from regular customers (b is false) with applicable conditions or default logic.

## Inputs / Expected Context
- Customer is a "Regular customer" (b is false)
- Order placed via Website (c is false)
- Merchandise subtotal is CNY 86 (d is false)
- No store-brand items (e is false)
- Order not placed on weekend (f is false)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f | provides: promotion decision]
2. Return the promotion label determined by the condition evaluation

## Verification
Confirm the promotion decision matches the first true condition in the evaluation sequence or defaults to "No promotion".

## Constraints / Guardrails
- Only applicable for regular customers (b is false)
- Requires all six facts (a-f) to be explicitly evaluated
- Cannot override shared logic without explicit condition truth
- Must use the canonical condition-evaluation-logic skill

## Output
Promotion label based on sequential condition evaluation or "No promotion" as default
