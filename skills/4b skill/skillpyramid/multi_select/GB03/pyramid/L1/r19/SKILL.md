---
name: multi-select-gb03-r19
description: |
  Gift Packing for Birthday and Gift Wrap
---

# Gift Packing for Birthday and Gift Wrap

## Purpose
A reusable capability to pack items for birthday orders with gift wrap when applicable.

## When to Use
- When the order has `birthday: true` and `gift_wrap: true`.
- When `member: true` may influence additional packaging decisions.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `member`: Boolean value indicating store membership status.

## Workflow
1. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c (Birthday card)]
2. Pack `e` (Decorative ribbon) if `gift_wrap` is true.
3. Pack `d` (Tasting sample) if `gift_wrap` is true.
4. Pack `f` (Extra cushioning pad) if `gift_wrap` is true.
5. Pack `a` (Tea) and `b` (Cookies) always.
6. Avoid packing `x` (Brand sticker) unless `member` is true (untested).
7. Seal only after confirming the box contains exactly one unit of each required item and no extras.

## Verification
- Confirm the box contains exactly one unit of `c`, `e`, `d`, `f`, `a`, and `b` when applicable.
- Ensure `c` is only present when `birthday` is true.
- Ensure no extra items are included beyond required quantities.

## Constraints / Guardrails
- Only applies when `birthday` is true and `gift_wrap` is true.
- Does not interfere with other packing rules (e.g., member status, first_order).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `c` (Birthday card), `e` (Ribbon), `d` (Sample), `f` (Pad), `a` (Tea), and `b` (Cookies) when `birthday` and `gift_wrap` are true, with no extras.
