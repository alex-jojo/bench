---
name: multi-select-gb05-r19
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes using standard item inclusion logic from `conditional-gift-item-inclusion` and profile-specific rules for non-standard items.

## When to Use
During gift box packing for orders with known attribute flags (birthday, gift_wrap, courier) and profile-specific item requirements.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)
- Profile-specific rules for non-standard items (e.g., cookies)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion of c, e, f based on attributes]
2. Pack **b (Cookies)** if required by profile-specific rules (likely always required, but uncertain due to limited data)
3. Seal the box **only** when all required items are present and no extras (e.g., a, d, x, y) are included

## Verification
- Confirm that items `c`, `e`, and `f` are included according to the `conditional-gift-item-inclusion` skill
- Confirm that **b (Cookies)** is included if required by profile-specific rules
- Confirm that no unneeded items (a, d, x, y) are present in the box

## Constraints / Guardrails
- This skill relies on `conditional-gift-item-inclusion` for standard item inclusion
- Profile-specific rules for non-standard items (e.g., cookies) must be evaluated separately
- Does not handle conditional requirements for items a, d, x, y

## Output
A gift box containing:
- Standard items `c`, `e`, and `f` as determined by `conditional-gift-item-inclusion`
- Non-standard items (e.g., b) as determined by profile-specific rules
- No unneeded items (a, d, x, y)
