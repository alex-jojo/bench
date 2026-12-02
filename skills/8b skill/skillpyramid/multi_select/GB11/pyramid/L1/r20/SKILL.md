---
name: multi-select-gb11-r20
description: |
  Gift Packing Skill: Profile-Specific Inclusion Rules with Conditional Reuse
---

# Gift Packing Skill: Profile-Specific Inclusion Rules with Conditional Reuse

## Purpose
Apply conditional item inclusion rules with profile-specific overrides for gift packing.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `member`, `first_order`, `gift_wrap`, `courier`, or `birthday` are known
- When excluding items like `y` (Coaster) based on profile-specific rules

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `courier`, `birthday`, `member`, `first_order`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `member`, `first_order`, `gift_wrap`, `courier`, `birthday` | provides: conditional item inclusion]
2. **Exclude** `y` (Coaster) from the box if it appears
3. **Seal** the box after confirming all required items are included (no extra items)

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items like `y` (Coaster) are packed
- Validate that `a` (Tea) and `b` (Cookies) are included for `member=true` and `first_order=true`

## Constraints / Guardrails
- Excludes `y` (Coaster) by default
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes, excluding `y` (Coaster)
