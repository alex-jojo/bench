---
name: multi-select-gb10-r17
description: |
  Gift Box Packing Policy (Delegates to Conditional Inclusion)
---

# Gift Box Packing Policy (Delegates to Conditional Inclusion)

## Purpose
Pack a gift box by delegating item inclusion decisions to the conditional-item-inclusion policy, ensuring compliance with order attributes.

## When to Use
Use this skill when packing a gift box for an order with known attributes (birthday, courier, gift_wrap, first_order).

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item from the output of the conditional-item-inclusion skill.
3. Seal the box after all required items are packed.

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion policy
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Only include items explicitly required by the conditional-item-inclusion policy
- Do not assume additional requirements beyond the tested conditions
- Exclude items like d, x, or y unless their inclusion is explicitly required by other attributes (not currently observed)

## Output
A sealed gift box containing exactly the items required by the conditional-item-inclusion policy based on the current order's attributes.
