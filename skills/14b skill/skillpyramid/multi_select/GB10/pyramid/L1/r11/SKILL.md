---
name: multi-select-gb10-r11
description: |
  Gift-Packing Skill for Profile-21 (with conditional item inclusion)
---

# Gift-Packing Skill for Profile-21

## Purpose
Pack a gift box for Profile-21 customers by delegating item inclusion decisions to a shared conditional policy.

## When to Use
Use when packing gift boxes for Profile-21 customers, where item requirements depend on order attributes like birthday, courier, gift_wrap, and first_order.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item from the output of the conditional-item-inclusion skill
3. Seal the box only after all required items are included

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion policy
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Do not assume additional requirements beyond the tested conditions
- Avoid including items like `d`, `x`, or `y` unless explicitly required by the policy

## Output
A correctly packed gift box containing only items required by the conditional-item-inclusion policy for the current order attributes.
