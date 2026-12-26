---
name: multi-select-gb10-r20
description: |
  Provisional Skill for Gift Packing with Conditional Inclusion
---

# Provisional Skill for Gift Packing with Conditional Inclusion

## Purpose
Pack gift boxes by delegating item inclusion logic to a shared conditional policy, ensuring compliance with order attributes.

## When to Use
Use when packing gift boxes for orders where item inclusion depends on attributes like `first_order` or `birthday`.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Pack one unit of each item identified by the conditional-item-inclusion skill.
3. Seal the box only when it contains exactly the items required by the conditional policy.

## Verification
- Confirm that the box contains exactly one unit of each item required by the conditional-item-inclusion skill.
- Ensure no items are present that were not explicitly required by the conditional policy.

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion skill.
- Do not assume additional requirements beyond the tested conditions.
- Avoid including items like `d`, `x`, or `y` unless their inclusion is explicitly required by the conditional policy.

## Output
A sealed gift box containing exactly the items required by the conditional-item-inclusion skill based on the current order's attributes.
