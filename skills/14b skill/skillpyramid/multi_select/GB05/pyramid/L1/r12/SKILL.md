---
name: multi-select-gb05-r12
description: |
  Profile-specific gift-packing with conditional item inclusion
---

# Multi-Select Gift Packing (Profile GB05-R12)

## Purpose
Pack gift boxes for orders with `birthday`: true and `member`: true, combining standard conditional items with profile-specific requirements.

## When to Use
When processing orders where:
- `birthday` is true
- `member` is true
- Additional profile-specific items (Tea/Cookies) are required

## Inputs / Expected Context
- Order attributes: `birthday`, `member`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon)
- Reuse reference to [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: conditional inclusion of c, e, f]

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: conditional inclusion of c, e, f]
2. Pack item `c` (Birthday card) first (rewarded)
3. Pack items `a` (Tea) and `b` (Cookies) in any order (each rewarded)
4. Pack item `e` (Decorative ribbon) last (rewarded)
5. Seal the box when all four items are present

## Verification
- Confirm item `c` is present only when `birthday` is true
- Confirm items `a` and `b` are present only when `birthday`: true and `member`: true
- Confirm item `e` is present only when `gift_wrap` is true (via shared skill)
- Ensure no other items (d, f, x, y) are included

## Constraints / Guardrails
- Only applies to orders with `birthday`: true and `member`: true
- Relies on shared skill for standard items c, e, f
- Does not handle courier-specific items (f) or non-member items
- Must be combined with other skills for complete packing logic

## Output
A gift box containing:
- `c` (Birthday card) when `birthday` is true
- `a` (Tea) and `b` (Cookies) when `birthday`: true and `member`: true
- `e` (Decorative ribbon) when `gift_wrap` is true
- No other items from the shelf
