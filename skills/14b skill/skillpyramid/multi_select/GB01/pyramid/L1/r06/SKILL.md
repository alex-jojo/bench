---
name: multi-select-gb01-r06
description: |
  Provisional Gift-Packing Skill (Instance R06) with conditional item inclusion
---

# Provisional Gift-Packing Skill (Instance R06)

## Purpose
Pack a gift box for a specific order profile, delegating conditional item inclusion to a reusable skill and avoiding unneeded items.

## When to Use
This skill applies when packing a gift box for an order with `birthday`: true, `first_order`: true, `member`: true, `gift_wrap`: false, and `courier`: true.

## Inputs / Expected Context
- Order attributes: `birthday`, `first_order`, `member`, `gift_wrap`, `courier`
- Shelf inventory with items `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Ribbon), `f` (Cushioning), `x` (Sticker), `y` (Coaster)
- Reuse of [reuse skill: conditional-item-inclusion | when: order attributes trigger | provides: conditional inclusion of c, e, f]

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes trigger | provides: conditional inclusion of c, e, f]
2. Avoid packing items `a`, `b`, or `d` under this profile (even if they appear on the shelf).
3. Seal the box only when it contains exactly the required items (e.g., `c` alone in this case).

## Verification
- Confirm that `c` is present if `birthday` is true (via the reused skill).
- Confirm that `e` and `f` are included if `gift_wrap` or `courier` are true (via the reused skill).
- Ensure items `a`, `b`, and `d` are excluded from the box.
- Verify that sealing only occurs when the box contains exactly the required items.

## Constraints / Guardrails
- Explicitly excludes `a`, `b`, and `d` under this profile, even if they might be required under other attribute combinations.
- Relies on the `conditional-item-inclusion` skill for handling `c`, `e`, and `f`.
- Does not override other packing rules for items not governed by the shared conditional logic.

## Output
A gift box containing exactly one unit of `c` (Birthday card) and no other items, as per the current order profile.
