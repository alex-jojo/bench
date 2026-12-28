---
name: multi-select-gb03-r18
description: |
  Pack and seal based on order attributes, including birthday card when applicable.
---

# Multi-Select GB03-R18

## Purpose
A reusable capability to pack and seal items based on order attributes, including conditional packing of the birthday card.

## When to Use
- When the order has `first_order: true`, `member: true`, `courier: true`, or `birthday: true`.

## Inputs / Expected Context
- `first_order`: Boolean value indicating if the order is the customer's first.
- `member`: Boolean value indicating store membership.
- `courier`: Boolean value indicating courier delivery.
- `birthday`: Boolean value indicating a birthday occasion.
- `gift_wrap`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. Pack item `a` (Tea) if `first_order: true` and `member: true`.
2. Pack item `b` (Cookies) if `member: true`.
3. Pack item `d` (Tasting sample) if `courier: true`.
4. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c (Birthday card)]
5. Pack item `e` (Decorative ribbon) if `gift_wrap: true` or `birthday: true`.
6. Pack item `f` (Extra cushioning pad) if `courier: true` or `gift_wrap: true`.
7. Pack item `x` (Brand sticker) if `member: true` or `first_order: true`.
8. Pack item `y` (Coaster) if `gift_wrap: true` or `courier: true`.
9. Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of each required item when sealing.
- Ensure the birthday card is packed only when `birthday: true`.

## Constraints / Guardrails
- Only applies when `first_order: true`, `member: true`, `courier: true`, or `birthday: true`.
- Does not interfere with other packing rules (e.g., gift_wrap, member, first_order).
- Assumes no conflicting conditions override the reuse of `pack-birthday-card-on-birthday`.

## Output
A box containing exactly one unit of each required item (a, b, d, c, e, f, x, y) when applicable, sealed only when conditions are met.
