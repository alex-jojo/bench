---
name: OD-od04-h07
description: |
  Applies "Free shipping" when an order includes a store-brand item and is placed on Saturday. Delegates to FIRST_ORDER_PROMOTION for first-order checks.
---

# OD-od04-h07

## Purpose
Applies "Free shipping" promotion for store-brand items placed on Saturday. Delegates first-order checks to a dedicated skill.

## When to Use
When an order includes a store-brand item (e) and is placed on Saturday (f), or when first-order status (a) is true and other conditions fail.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: App usage
- d: Subtotal ≥200
- e: Store-brand item
- f: Saturday/Sunday placement

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
2. If a is false, check if e (store-brand) and f (Saturday) are both true.
3. If both e and f are true, apply "Free shipping".
4. If neither condition applies, default to "No promotion".

## Verification
Confirm "Free shipping" when e and f are true. Validate "Double points" applies only when a is true and other conditions fail.

## Constraints / Guardrails
- Does not override "Double points" when a is true.
- Prioritizes e and f as secondary conditions after first-order check.
- Only applies "Free shipping" when both e and f are explicitly true.

## Output
"Free shipping" if e and f are true; "Double points" if a is true; otherwise "No promotion".
