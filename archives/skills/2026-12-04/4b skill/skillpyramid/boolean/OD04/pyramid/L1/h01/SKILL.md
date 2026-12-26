---
name: OD-od04-h01
description: |
  Determines promotion based on prioritized conditions, delegating first-order checks to FIRST_ORDER_PROMOTION.
---

# OD-od04-h01

## Purpose
Applies promotion logic by prioritizing first-order conditions and delegating to specialized skills.

## When to Use
When evaluating promotions for an order, prioritize condition a (first order) and delegate to FIRST_ORDER_PROMOTION for a-specific logic.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: App usage
- d: Subtotal
- e: Store-brand item
- f: Order day

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: Promotion result]
2. If a is false, check membership (b) or app usage (c) for applicable promotions.
3. If none apply, default to "No promotion".

## Verification
Confirm "Double points" is applied when a is true. Validate that other conditions (b/c) are evaluated only when a is false.

## Constraints / Guardrails
- Delegates to FIRST_ORDER_PROMOTION exclusively when a is true.
- Maintains prioritization of a over other conditions.
- Does not evaluate b/c unless a is false.

## Output
"Double points" if a is true; otherwise, delegates to other promotion logic.
