---
name: multi-select-gb10-r03
description: |
  Provisional Gift-Packing Skill with Conditional Inclusion
---

# Provisional Gift-Packing Skill with Conditional Inclusion

## Purpose
Pack a gift box using predefined conditional rules for item inclusion, delegating attribute-based decisions to a shared policy.

## When to Use
When packing a gift box for an order with known attributes (birthday, courier, gift_wrap, first_order).

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack each item identified by the conditional-item-inclusion skill.
3. Seal the box only when all required items are included and no extras.

## Verification
- Confirm that the box contains exactly one unit of each item required by the current order attributes
- Ensure no unneeded items are present in the box

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Follow the output of the shared conditional-item-inclusion skill strictly

## Output
A sealed gift box containing only the items determined by the conditional-item-inclusion policy for the current order.
