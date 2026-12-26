---
name: multi-select-gb10-r18
description: |
  Provisional Skill for Gift Box Packing with Conditional Inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box according to conditional item inclusion rules based on order attributes, delegating to a shared policy for item selection.

## When to Use
When processing an order with known attributes (birthday, courier, gift_wrap, first_order) and needing to pack a gift box with specific items.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item from the output of the conditional-item-inclusion skill (one unit per item)
3. Seal the box only when all required items are present (no extra items)

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion policy
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Do not assume additional requirements beyond the tested conditions
- Avoid including items like d, x, or y unless their inclusion is explicitly required by the policy

## Output
A sealed gift box containing exactly one unit of each item required by the conditional-item-inclusion policy based on the current order's attributes.
