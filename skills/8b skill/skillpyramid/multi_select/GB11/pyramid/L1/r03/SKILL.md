---
name: multi-select-gb11-r03
description: |
  Gift box packing policy with conditional item inclusion based on order attributes
---

## Purpose
Apply conditional rules to include specific items in the gift box based on order attributes, with exclusions for unneeded items.

## When to Use
- When packing a gift box for an order with known attributes
- When order attributes like `gift_wrap`, `birthday`, or `member` are relevant

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `birthday`, `member`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, member | provides: conditional item inclusion]
2. Exclude `y` (Coaster) from the box
3. If `gift_wrap` is true, additionally pack `d` (Tasting sample)
4. If `member` is true, exclude `a` (Tea) from the box
5. Seal the box once all required items are included (no extra units)

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items like `y` are packed
- Validate `d` is included for `gift_wrap` and `a` is excluded for `member`

## Constraints / Guardrails
- Assumes `gift_wrap` requires `e` and `x` (from conditional-item-inclusion)
- Excludes `y` and `a` for `member` based on R03-specific rules
- Does not handle `courier` or `first_order` attributes

## Output
- A box containing only items required by the active order attributes (excluding `y` and `a` for `member`)
