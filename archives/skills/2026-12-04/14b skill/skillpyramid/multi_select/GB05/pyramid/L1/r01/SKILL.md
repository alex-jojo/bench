---
name: multi-select-gb05-r01
description: |
  Gift Box Packing Skill with conditional item inclusion via shared logic
---

# Gift Box Packing Skill

## Purpose
Pack gift boxes with profile-specific items and conditional standard gift items using a shared logic component for standard items (c, e, f).

## When to Use
When preparing gift boxes for orders with specific customer profiles and attribute flags.

## Inputs / Expected Context
- Order attributes: `first_order`, `gift_wrap`, `member`, `courier`, `birthday`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker), y (Coaster)
- Reuse reference to [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: conditional inclusion of c, e, f]

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** for this profile (first_order: true, gift_wrap: true).
2. Include **d (Tasting sample)** for first-time customers (`first_order`: true).
3. Include **x (Brand sticker)** if the customer is a store member (`member`: true).
4. Include **y (Coaster)** for gift wrapping (`gift_wrap`: true).
5. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: conditional inclusion of c, e, f]
6. Seal the box **only** when all required items are present and no extras.

## Verification
- Confirm **a**, **b**, **d**, **x**, and **y** are included per profile rules
- Confirm **c**, **e**, and **f** are included per conditional-gift-item-inclusion rules
- Ensure no items are excluded unless explicitly stated by rules

## Constraints / Guardrails
- **a** and **b** are always required for this profile
- **x** is required only when `member`: true
- **y** is required only when `gift_wrap`: true
- **d** is required only when `first_order`: true
- Must combine with conditional-gift-item-inclusion for full standard item logic

## Output
A sealed gift box containing exactly:
- a (Tea)
- b (Cookies)
- d (Tasting sample)
- x (Brand sticker) if `member`: true
- y (Coaster) if `gift_wrap`: true
- c (Birthday card), e (Ribbon), f (Cushioning) per conditional-gift-item-inclusion
