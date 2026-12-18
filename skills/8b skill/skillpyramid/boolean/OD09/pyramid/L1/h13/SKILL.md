---
name: od-od09-h13
description: |
  Applies "CNY 20 off" promotion when store-brand item (e) or weekend (f) conditions are prioritized via condition-order-evaluator.
---

# CNY 20 Off Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when store-brand items or weekend orders meet condition priority rules using the condition-order-evaluator.

## When to Use
When evaluating promotions for orders containing store-brand items (e) or placed on weekends (f), with condition-checking order defined by condition-order-evaluator.

## Inputs / Expected Context
- Order facts: e (store-brand item), f (weekend), and other conditions from a-f.
- Default promotion: "No promotion" if no conditions are met.

## Workflow
1. [reuse skill: condition-order-evaluator | when: e or f is first condition | provides: prioritized promotion result]
2. If evaluator returns "CNY 20 off", apply promotion.
3. Otherwise, use default promotion.

## Verification
Confirm "CNY 20 off" is applied when e/f is prioritized, with default used otherwise.

## Constraints / Guardrails
- Requires condition-order-evaluator to handle priority logic.
- Assumes e/f are evaluated before other conditions in the sequence.
- Does not handle promotion-to-condition mapping; relies on external rules.

## Output
"CNY 20 off" promotion if e/f is prioritized, otherwise default promotion.
