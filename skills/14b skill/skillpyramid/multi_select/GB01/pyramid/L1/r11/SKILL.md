---
name: multi-select-gb01-r11
description: |
  Provisional Gift-Packing Skill with core rule delegation
---

# Provisional Gift-Packing Skill

## Purpose
Pack base items (a, b, d) and delegate conditional items (c, e, f) to core rule-based logic for consistent gift-box assembly.

## When to Use
Used for gift-box packing when:
- Order slip includes `first_order`, `birthday`, `gift_wrap`, and `courier` attributes
- Shelf contains items a, b, c, d, e, f, x, y

## Inputs / Expected Context
- Order slip with `first_order`, `birthday`, `gift_wrap`, and `courier` attributes
- Shelf with items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Pack **b (Cookies)** and **a (Tea)** first (rewarded steps)
2. Add **d (Tasting sample)** if `first_order` is true
3. [reuse skill: core-packing-rules | when: birthday, gift_wrap, courier attributes are true | provides: packs c, e, f as needed]
4. Avoid **x (Brand sticker)** unless `member` and `gift_wrap` are both true (untested here)
5. Seal the box only when it contains exactly the required items (no extras or omissions)

## Verification
- Confirm presence of item d when `first_order` is true
- Confirm presence of items a and b (always packed)
- Ensure no extra copies of any items are added
- Validate that core-packing-rules is called with correct attribute context

## Constraints / Guardrails
- Always pack a and b first regardless of attributes
- Only avoids x under untested conditions (`member` + `gift_wrap`)
- Must be used with core-packing-rules for conditional items
- Cannot modify or validate items outside its scope

## Output
Gift box containing:
- Always: a (Tea), b (Cookies)
- When `first_order`: d (Tasting sample)
- When `birthday`: c (Birthday card)
- When `gift_wrap`: e (Decorative ribbon)
- When `courier`: f (Extra cushioning pad)
- Avoids x (Brand sticker) unless `member` and `gift_wrap` are true
