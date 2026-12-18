---
name: od-od09-h16
description: |
  Applies "CNY 20 off" promotion when conditions are met, using condition-order-evaluator for prioritized condition checking.
---

# CNY 20 Off Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when the merchandise subtotal meets the threshold, using a shared condition evaluation workflow.

## When to Use
When determining promotions based on subtotal thresholds, with condition priority defined by a separate evaluator.

## Inputs / Expected Context
- Fact d (subtotal ≥200) as the first condition in the evaluation sequence.
- Fact e (store-brand item) as the second condition.
- Fact f (order placed on Saturday or Sunday) as the third condition.
- Default promotion "No promotion" if all conditions are false.

## Workflow
[reuse skill: condition-order-evaluator | when: d, e, f are the three conditions | provides: prioritized promotion selection]
If the evaluator returns "CNY 20 off" (when d is true), apply the promotion. Otherwise, use the evaluator's result.

## Verification
Confirm "CNY 20 off" is applied when d is true and no earlier conditions override it.

## Constraints / Guardrails
- Requires condition-order-evaluator to be defined with d, e, f as the three conditions.
- Does not handle promotion-to-condition mapping; assumes external rules.

## Output
The promotion applied based on the first true condition or the default.
