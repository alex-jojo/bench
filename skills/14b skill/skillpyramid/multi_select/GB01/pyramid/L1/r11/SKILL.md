---
name: multi-select-gb01-r11
description: |
  Gift Packing Skill (Profile-22) with conditional item inclusion delegation
---

# Gift Packing Skill (Profile-22)

## Purpose
Pack gift boxes for Profile-22 customers, delegating conditional item inclusion to a shared atomic skill while maintaining profile-specific rules for first_order, member, and untested items.

## When to Use
Triggered for gift box packing when:
- `first_order` is true
- `member` is true
- `courier` is true (delegated)
- `birthday` is true (delegated)
- `gift_wrap` is true (delegated)

## Inputs / Expected Context
- Order attributes: `first_order`, `member`, `courier`, `birthday`, `gift_wrap` (boolean values)
- Shelf inventory for items a (Tea), b (Cookies), x (Brand sticker), d (Tasting sample), y (Coaster)
- Access to the `conditional-item-inclusion` skill for courier, birthday, and gift_wrap conditions

## Workflow
1. [reuse skill: conditional-item-inclusion | when: courier, birthday, or gift_wrap attributes are true | provides: conditional inclusion of c, e, f]
2. Pack `a` (Tea) and `b` (Cookies) if `first_order` is true.
3. Pack `x` (Brand sticker) if `member` is true.
4. Consider packing `d` (Tasting sample) as an untested possibility (no confirmed rule).
5. Do not pack `y` (Coaster) - no evidence for inclusion.

## Verification
- Confirm `a`, `b`, and `x` are present if their respective attributes are true
- Verify `conditional-item-inclusion` skill has correctly handled c, e, f based on order attributes
- Ensure no extra copies of any items are added
- Confirm `d` and `y` are excluded unless explicitly required

## Constraints / Guardrails
- Only applies to Profile-22 customers
- Does not override the `conditional-item-inclusion` skill's output
- Maintains uncertainty around `d` (Tasting sample) and `y` (Coaster)
- Single example constraint remains in effect

## Output
A gift box containing:
- `a` (Tea) and `b` (Cookies) if `first_order` is true
- `x` (Brand sticker) if `member` is true
- Items `c`, `e`, and/or `f` as determined by the `conditional-item-inclusion` skill
- No `y` (Coaster)
- `d` (Tasting sample) only if explicitly required (unconfirmed)
