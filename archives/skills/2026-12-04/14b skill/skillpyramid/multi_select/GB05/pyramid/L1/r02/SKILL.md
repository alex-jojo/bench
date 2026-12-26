---
name: multi-select-gb05-r02
description: |
  Gift-Packing Skill (Profile-23) with conditional item inclusion
---

# Gift-Packing Skill (Profile-23)

## Purpose
Pack gift boxes for Profile-23 orders using attribute-based inclusion of standard items and profile-specific rules for other items.

## When to Use
During gift box packing for Profile-23 orders with known attribute flags.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`, `member`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion of c, e, f based on attributes]
2. Check if `first_order` and `member` are both true → include item `b` (Cookies)
3. Check if `member` is true → include item `d` (Tasting sample)
4. Check if `first_order` is true → include item `a` (Tea)
5. Seal the box only when all required items are included and no extras

## Verification
- Confirm standard items (c, e, f) are included according to `conditional-gift-item-inclusion`
- Confirm `b` is present only when `first_order` and `member` are both true
- Confirm `d` is present only when `member` is true
- Confirm `a` is present only when `first_order` is true

## Constraints / Guardrails
- Standard items (c, e, f) are strictly handled by `conditional-gift-item-inclusion`
- Profile-specific items (a, b, d) are conditionally included based on attribute combinations
- Do not add items not explicitly linked to order attributes

## Output
A gift box containing:
- Standard items (c, e, f) as determined by `conditional-gift-item-inclusion`
- Profile-specific items (a, b, d) based on attribute combinations
