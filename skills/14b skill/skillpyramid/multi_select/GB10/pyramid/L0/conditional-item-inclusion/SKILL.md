---
name: conditional-item-inclusion
description: |
  Determine item inclusion based on order attributes (birthday, courier, gift_wrap, first_order)
---

# Conditional Item Inclusion Policy

## Purpose
Evaluate order attributes to determine which items should be included in the gift box according to predefined conditional rules.

## When to Use
Whenever packing a gift box, this skill should be used to check which items are required based on the current order's attributes.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
[reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules]
1. Check if `birthday` is true → include item `c` (Birthday card)
2. Check if `courier` is true → include item `f` (Extra cushioning pad)
3. Check if `gift_wrap` is true → include item `e` (Decorative ribbon)
4. Check if `first_order` is true → include items `a` (Tea) and `b` (Cookies)
5. Exclude all other items unless explicitly required by other unobserved attributes

## Verification
- Confirm that the box contains exactly one unit of each item required by the current order attributes
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by the observed attributes
- Do not assume additional requirements beyond the tested conditions
- Avoid including items like `d`, `x`, or `y` unless their inclusion is explicitly required by other attributes (not currently observed)

## Output
A list of items that should be included in the gift box based on the current order's attributes, ready for packing and sealing.
