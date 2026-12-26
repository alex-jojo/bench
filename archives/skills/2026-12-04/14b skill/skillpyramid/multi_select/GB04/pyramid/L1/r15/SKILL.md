---
name: multi-select-gb04-r15
description: |
  Gift-Packing Skill for Profile-06 with delegated birthday card logic
---

# Gift-Packing Skill for Profile-06

## Purpose
Pack a gift box according to conditional rules for multiple items, with delegated handling of birthday card inclusion.

## When to Use
This skill is used when processing gift-packing tasks for Profile-06 customers, particularly when order attributes like `first_order`, `member`, `birthday`, `gift_wrap`, or `courier` are present.

## Inputs / Expected Context
- Order attributes (`first_order`, `member`, `birthday`, `gift_wrap`, `courier`)
- Shelf inventory availability for items a, b, c, d, e, f
- Access to the `include-birthday-card-when-birthday-true` skill

## Workflow
1. [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: include item c if needed]
2. If `first_order` is true, pack items a (Tea) and d (Tasting sample)
3. If `member` is true, pack item b (Cookies)
4. If `gift_wrap` is true, pack item e (Decorative ribbon)
5. If `courier` is true, pack item f (Extra cushioning pad)
6. Seal the box when exactly one unit of each required item is present, with no extra items

## Verification
- Confirm that the `include-birthday-card-when-birthday-true` skill has correctly handled item c (Birthday card)
- Confirm items a, b, d, e, f are packed according to their respective conditions
- Confirm the box contains no extra items and exactly one unit of each required item

## Constraints / Guardrails
- Only applicable when order attributes are explicitly true or false
- Does not handle item x (Brand sticker) or y (Coaster) inclusion
- Assumes shelf inventory availability for required items

## Output
- A gift box containing items a, b, c, d, e, or f based on order attributes
- A sealed box with exactly one unit of each required item and no extras
