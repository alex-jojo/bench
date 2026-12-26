---
name: multi-select-gb06-r19
description: |
  Skill: Gift Box Packing Policy with conditional first-order item inclusion
---

# Gift Box Packing Policy with Conditional First-Order Items

## Purpose
Pack gift boxes according to observed rules, including conditional inclusion of items based on first_order status through a reusable atomic skill.

## When to Use
When processing an order with specific attributes like birthday, first_order, or gift_wrap.

## Inputs / Expected Context
- Order slip with attributes (birthday, first_order, gift_wrap)
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon)

## Workflow
1. Pack one unit of **c (Birthday card)** if `birthday` is true.
2. If `first_order` is true:
   [reuse skill: conditional-first-order-items | when: first_order: true | provides: includes a, b, d]
3. Seal the box when all required items are included and no extra items are present.

## Verification
- Confirm **c** is included if `birthday` is true.
- Confirm **a, b, d** are included if `first_order` is true via the reused skill.
- Ensure no other items are present unless explicitly required by other rules.

## Constraints / Guardrails
- Only applies to `birthday` and `first_order` attributes.
- Does not handle exclusion rules for other items.
- Does not consider `gift_wrap` or `courier` attributes in this version.

## Output
A gift box containing:
- **c (Birthday card)** if `birthday` is true.
- **a (Tea), b (Cookies), d (Tasting sample)** if `first_order` is true.
