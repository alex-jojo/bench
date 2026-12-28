---
name: multi-select-gb03-r05
description: |
  Gift Packing for Birthday and Gift Wrap with First Order
---

# Gift Packing for Birthday and Gift Wrap with First Order

## Purpose
Packs items for a birthday order with gift wrap and first order considerations.

## When to Use
- When the order has `birthday: true`, `gift_wrap: true`, and `first_order: true`.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `first_order`: Boolean value indicating if this is the customer's first purchase.

## Workflow
1. **Pack `a`** if `first_order` is true.
2. **Pack `b`** if `first_order` is true.
3. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c (Birthday card)]
4. **Pack `e`** if `gift_wrap` is true.
5. **Pack `d`** if `gift_wrap` is true (untested possibility).
6. **Seal** when the box contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, `c`, `e`, and `d` (if applicable) when all conditions are met.
- Ensure `f`, `x`, and `y` are excluded as they are never required.

## Constraints / Guardrails
- Only applies when `birthday` is true and `first_order` is true.
- Does not interfere with other packing rules (e.g., gift_wrap).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `a`, `b`, `c`, `e`, and `d` (if applicable) when all conditions are met, sealed properly.
