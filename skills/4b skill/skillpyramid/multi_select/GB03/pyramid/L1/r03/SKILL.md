---
name: multi-select-gb03-r03
description: |
  When to use multi-select-gb03-r03.
---

# Gift Packing Based on Birthday and Gift Wrap

## Purpose
A reusable capability to pack items based on birthday and gift wrap attributes.

## When to Use
- When the order has `birthday: true` and `gift_wrap: true`.
- When additional items (a, b, e) are required based on these attributes.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `member`: Boolean value (optional, but relevant for other conditions).
- `first_order`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. [reuse skill: pack-birthday-card-on-birthday | when: birthday: true | provides: pack c]
2. Pack `e` if `gift_wrap` is true.
3. Pack `a` and `b` if both `gift_wrap` and `birthday` are true.
4. Seal the box only when it contains exactly one unit of each required item (c, e, a, b) and no others.

## Verification
- Confirm the box contains exactly one unit of `c` when `birthday` is true.
- Ensure `e` is packed when `gift_wrap` is true.
- Verify `a` and `b` are packed only when both `gift_wrap` and `birthday` are true.
- Ensure the box is sealed only when all required items are present once.

## Constraints / Guardrails
- Only applies when `birthday` is true and `gift_wrap` is true for items `e`, `a`, and `b`.
- Does not interfere with other packing rules (e.g., `member`, `first_order`).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `c` (Birthday card), `e` (Decorative ribbon), `a` (Tea), and `b` (Cookies) when `birthday` and `gift_wrap` are true, sealed properly.
