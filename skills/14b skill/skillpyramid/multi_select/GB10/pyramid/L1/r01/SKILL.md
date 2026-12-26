---
name: multi-select-gb10-r01
description: |
  Gift-Packing Skill with Conditional Inclusion Delegation
---

# Gift-Packing Skill with Conditional Inclusion Delegation

## Purpose
Pack a gift box by delegating conditional item inclusion to a shared policy, then seal the box according to the computed requirements.

## When to Use
When processing an order with known attributes (birthday, courier, gift_wrap, first_order) and a fixed shelf of available items.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of required items]
2. Seal the box only when it contains exactly one unit of every item returned by the conditional-item-inclusion skill, with no additional items.

## Verification
- Confirm the box contains exactly the items returned by the conditional-item-inclusion skill
- Ensure no unneeded items are present (e.g., y (Coaster) is explicitly excluded unless required by unobserved attributes)

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Avoid assuming additional requirements beyond the tested conditions
- Do not include items like d, x, or y unless explicitly required by unobserved attributes

## Output
A sealed gift box containing exactly the items determined by the conditional-item-inclusion policy for the current order attributes.
