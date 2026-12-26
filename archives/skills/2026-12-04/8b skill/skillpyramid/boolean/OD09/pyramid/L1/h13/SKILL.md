---
name: od-od09-h13
description: |
  Applies "CNY 20 off" promotion for store-brand items when e is the first true condition
---

# Store-Brand Item Promotion

## Purpose
Applies the "CNY 20 off" promotion specifically for orders containing store-brand items when condition e is the first true condition in the evaluation sequence.

## When to Use
When evaluating promotions for orders with store-brand items (fact e) and condition e must be the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e → "CNY 20 off")

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked in order | provides: first-true-condition promotion logic]
If the first true condition is e (store-brand item), apply "CNY 20 off". For all other cases, follow the evaluation sequence's default behavior.

## Verification
Confirm the promotion is "CNY 20 off" only when e is the first true condition. Validate condition order adherence and proper delegation to the shared evaluation skill.

## Constraints / Guardrails
- Relies on condition-evaluation-sequence for sequential checking
- Only applies "CNY 20 off" for e as the first true condition
- Must ensure condition e is explicitly checked after a-b-c-d in the sequence

## Output
The promotion applied based on the first true condition in the evaluation sequence, with priority given to e for "CNY 20 off" when applicable.
