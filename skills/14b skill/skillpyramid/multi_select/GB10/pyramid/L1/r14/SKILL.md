---
name: multi-select-gb10-r14
description: |
  Gift Box Packing with Conditional Item Inclusion (Instance: profile-14)
---

# Gift Box Packing with Conditional Item Inclusion (Instance: profile-14)

## Purpose
Pack a gift box using predefined conditional rules for item inclusion based on order attributes, delegating logic to a shared skill.

## When to Use
When processing an order with specific attributes (birthday, courier, gift_wrap, first_order) that determine which items should be included in the gift box.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item from the output of the conditional-item-inclusion skill in any order.
3. Seal the box after all required items are added (no duplicates or omissions).

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion skill
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion skill
- Follow the output of the shared skill strictly; do not assume additional requirements
- Avoid including items like `d`, `x`, or `y` unless explicitly required by the shared skill

## Output
A sealed gift box containing exactly the items determined by the conditional-item-inclusion skill for the current order attributes.
