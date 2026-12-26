---
name: multi-select-gb10-r07
description: |
  Provisional Gift-Packing Skill with Conditional Inclusion Delegation
---

# Provisional Gift-Packing Skill with Conditional Inclusion Delegation

## Purpose
Pack gift boxes by delegating item inclusion decisions to a shared conditional logic module, ensuring compliance with order attributes (birthday, courier, gift_wrap, first_order).

## When to Use
When processing gift orders with known attributes, this skill uses the `conditional-item-inclusion` policy to determine required items and pack them accordingly.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean)
- Available items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: item inclusion list]
2. Pack exactly the items returned by the conditional-item-inclusion policy (one unit each)
3. Seal the box only when all required items are present and no extraneous items are included

## Verification
- Confirm the box contains exactly the items specified by the conditional-item-inclusion policy for the current order attributes
- Ensure no items are added or omitted based on unobserved attributes (e.g., member status, unspecified preferences)

## Constraints / Guardrails
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Do not assume additional requirements beyond the tested conditions (e.g., no automatic inclusion of d, x, or y)
- Follow the shared policy even if previous episodes showed conflicting results (e.g., a/b inclusion for first_order)

## Output
A correctly packed gift box containing only the items required by the conditional-item-inclusion policy for the current order attributes.
