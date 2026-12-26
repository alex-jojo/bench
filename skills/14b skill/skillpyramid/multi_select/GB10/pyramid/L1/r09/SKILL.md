---
name: multi-select-gb10-r09
description: |
  Gift-Packing Skill (Revised with Conditional Inclusion)
---

# Gift-Packing Skill (Revised with Conditional Inclusion)

## Purpose
Pack a gift box by delegating item inclusion decisions to a shared conditional logic skill, ensuring compliance with order attributes.

## When to Use
When processing an order with attributes like birthday, courier, gift_wrap, or first_order that determine required items.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: list of required items]
2. Pack exactly one unit of each item identified by the conditional-item-inclusion skill.
3. Seal the box only when it contains **exactly** the required items and no extraneous items.

## Verification
- Confirm the box contains **only** items explicitly required by the conditional-item-inclusion skill for the current order attributes.
- Ensure no unneeded items (e.g., d, x, y) are present unless explicitly required by the conditional logic.

## Constraints / Guardrails
- Do not include items not returned by the conditional-item-inclusion skill.
- Do not assume additional requirements beyond the tested conditions in the shared skill.
- Seal only after verifying the box matches the conditional skill's output.

## Output
A sealed gift box containing **only** items required by the current order attributes, as determined by the conditional-item-inclusion skill.
