---
name: multi-select-gb03-r06
description: |
  Gift Box Packing for Birthday and First Order with Courier Delivery
---

# Gift Box Packing for Birthday and First Order with Courier Delivery

## Purpose
Packing items for a birthday order with first purchase and courier delivery, including reusable birthday card packing.

## When to Use
- When the order has `birthday: true`, `first_order: true`, and `courier: true`.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `first_order`: Boolean value indicating if the customer's first purchase.
- `courier`: Boolean value indicating delivery method.
- `gift_wrap`: Boolean value (optional, but relevant for other conditions).
- `member`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. [reuse skill: pack-birthday-card-on-birthday | when: birthday: true | provides: pack birthday card]
2. If `first_order` is true and `courier` is true, pack `a` (Tea) and `b` (Cookies).
3. If `courier` is true and `first_order` is true, pack `d` (Tasting sample).
4. Seal the box only after all required items are packed, ensuring no extras.

## Verification
- Confirm the box contains exactly one unit of `c` (Birthday card) when `birthday` is true.
- Ensure `a`, `b`, and `d` are packed when `first_order` and `courier` are true.
- Verify the box is sealed with no additional items beyond required conditions.

## Constraints / Guardrails
- Only applies when `birthday: true`, `first_order: true`, and `courier: true`.
- Does not interfere with other packing rules (e.g., gift_wrap, member).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `c` (Birthday card), `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `birthday`, `first_order`, and `courier` are true, sealed with no extras.
