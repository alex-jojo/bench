---
name: multi-select-gb10-r15
description: |
  Gift-Packing Skill for Profile-06 with conditional item inclusion
---

# Gift-Packing Skill for Profile-06

## Purpose
Pack gift boxes for customers with specific membership and first-order status, using conditional item inclusion rules based on order attributes.

## When to Use
When handling orders where `first_order` is true and `member` is true, this skill should be used to determine and pack required items.

## Inputs / Expected Context
- Order attributes: `first_order` (true), `member` (true)
- Available items: a (Tea), b (Cookies), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: item inclusion rules]
2. Pack one unit of each item identified by the conditional-item-inclusion skill.
3. Seal the box when exactly one unit of each required item is present.

## Verification
- Confirm the box contains items a (Tea) and b (Cookies) as required by `first_order` and `member` being true.
- Ensure no unneeded items (like d, f, x, y) are present unless explicitly required by other attributes (not observed here).

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion skill.
- Avoid assumptions about additional requirements beyond the tested conditions.

## Output
A sealed gift box containing exactly one unit of items a (Tea) and b (Cookies), as determined by the conditional-item-inclusion skill.
