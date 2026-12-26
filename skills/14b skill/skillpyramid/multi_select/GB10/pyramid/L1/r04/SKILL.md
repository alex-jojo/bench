---
name: multi-select-gb10-r04
description: |
  Provisional Gift-Packing Skill (Instance: profile-12) using conditional item inclusion
---

# Provisional Gift-Packing Skill (Instance: profile-12)

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes, using a reusable policy for determining required items.

## When to Use
When processing an order with known attributes (birthday, courier, gift_wrap, first_order) that requires gift box packing.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item identified by the conditional-item-inclusion skill
3. Seal the box when all required items are packed (no extras)

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion policy
- Ensure no unneeded items are present in the box (e.g., d, x, y)

## Constraints / Guardrails
- Must use conditional-item-inclusion to determine required items
- Cannot include items not explicitly required by the policy
- Must follow the output list from conditional-item-inclusion without modification

## Output
A sealed gift box containing exactly one unit of each item required by the conditional-item-inclusion policy for the current order attributes.
