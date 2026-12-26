---
name: multi-select-gb10-r06
description: |
  Gift Box Packing with Conditional Item Inclusion
---

# Gift Box Packing with Conditional Item Inclusion

## Purpose
Pack a gift box by delegating item selection to the conditional-item-inclusion policy, ensuring compliance with order attributes.

## When to Use
When processing an order that requires gift box packing, especially when order attributes like `birthday`, `courier`, `gift_wrap`, or `first_order` may affect item selection.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules]
2. Pack each item identified by the conditional-item-inclusion policy.
3. Seal the box only when all required items are included and no unneeded items are present.

## Verification
- Confirm that the box contains exactly one unit of each item required by the current order attributes as determined by the conditional-item-inclusion policy.
- Ensure no unneeded items are present in the box.

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy.
- Do not assume additional requirements beyond the tested conditions in the shared policy.
- Avoid including items like `d`, `x`, or `y` unless their inclusion is explicitly required by the conditional-item-inclusion policy.

## Output
A properly packed gift box containing only the items required by the current order attributes, as determined by the conditional-item-inclusion policy, ready for sealing.
