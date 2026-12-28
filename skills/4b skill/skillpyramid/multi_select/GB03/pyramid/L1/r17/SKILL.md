---
name: multi-select-gb03-r17
description: |
  Gift Box Packing Policy for Profile-17 with reusable birthday card packing
---

# Gift Box Packing Policy for Profile-17

## Purpose
Packs a gift box based on order attributes, including a reusable birthday card packing operation.

## When to Use
- When packing a gift box for an order with specific attribute conditions.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value (optional, but relevant for other conditions).
- `member`: Boolean value (optional, but relevant for other conditions).
- `first_order`: Boolean value (optional, but relevant for other conditions).
- `courier`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. Pack items based on the following conditions:
   - [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]
   - a (Tea): Required when `first_order` is false.
   - b (Cookies): Required when `gift_wrap` is false.
   - d (Tasting sample): Required when `courier` is true.
   - e (Decorative ribbon): Required when `birthday` is true.
   - f (Extra cushioning pad): Required when `courier` is true.
   - x (Brand sticker): Required when `member` is false.
   - y (Coaster): May be required when `courier` is true (untested in this profile).

2. Seal only when the box contains exactly one unit of every required item and no others.

## Verification
- Confirm the box contains exactly one unit of each required item when conditions are met.
- Ensure the birthday card (c) is packed only when `birthday` is true.
- Validate that no extra items are included beyond required conditions.

## Constraints / Guardrails
- Only applies when `birthday` is true for the birthday card.
- Does not interfere with other packing rules (e.g., gift_wrap, member, first_order).
- Assumes no conflicting conditions override the reuse reference.
- Unconfirmed requirements for `y` (Coaster) remain untested.

## Output
A box containing exactly one unit of each required item based on the specified conditions, with the birthday card (c) included only when `birthday` is true.
