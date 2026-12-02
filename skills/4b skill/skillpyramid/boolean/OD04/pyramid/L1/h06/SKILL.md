---
name: OD-od04-h06
description: |
  Applies "Double points" promotion when the customer's first order (a) is true, delegating to the FIRST_ORDER_PROMOTION skill for prioritized evaluation.
---

# OD-od04-h06

## Purpose
Applies "Double points" promotion based on first-order status, delegating to a specialized skill for condition prioritization.

## When to Use
When the customer's first order status (a) is true, and no other conditions override this.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- e: Order includes store-brand item (used in subsequent conditions if a is false)

## Workflow
1. Check if the customer is a first-time orderer (a) is true.
2. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
3. If a is false, evaluate other conditions (e, b, c, d, f) for alternative promotions.

## Verification
Confirm "Double points" is applied when a is true. Validate that other conditions are only evaluated if a is false.

## Constraints / Guardrails
- Only applies when a is true; does not evaluate other conditions.
- Delegates to FIRST_ORDER_PROMOTION for prioritized first-order checks.
- e is used in subsequent conditions if a is false.

## Output
"Double points" if a is true; otherwise, delegates to other promotions.
