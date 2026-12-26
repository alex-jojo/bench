---
name: multi-select-gb10-r08
description: |
  Gift Box Packing with Conditional Item Inclusion
---

# Gift Box Packing with Conditional Item Inclusion

## Purpose
Pack a gift box using predefined conditional rules for item inclusion based on order attributes.

## When to Use
When processing an order with known attributes (birthday, courier, gift_wrap, first_order) and needing to pack a gift box with appropriate items.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: item inclusion rules]
2. Pack exactly one unit of each item identified by the conditional-item-inclusion skill
3. Seal the box when all required items are included and no unneeded items are present

## Verification
- Confirm the box contains exactly one unit of each item required by the conditional-item-inclusion skill
- Ensure no items are present that were not explicitly required by the conditional rules

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion skill
- Do not assume additional requirements beyond the tested conditions
- Follow the output of the conditional-item-inclusion skill as the authoritative source for item inclusion

## Output
A properly packed gift box containing exactly the items required by the conditional-item-inclusion skill based on the current order attributes.
