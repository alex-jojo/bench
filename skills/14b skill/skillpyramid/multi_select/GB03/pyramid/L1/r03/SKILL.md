---
name: multi-select-gb03-r03
description: |
  Skill: Gift Box Packing for Profile-09 with conditional item inclusion via shared logic
---

# Gift Box Packing for Profile-09

## Purpose
Pack a gift box for Profile-09 customers, using a shared conditional-item-inclusion skill for attribute-based logic and including default items.

## When to Use
This skill is used when packing a gift box for Profile-09 customers, where conditional items are determined by the `conditional-item-inclusion` skill and default items (`a`, `b`) are always included.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Observed inclusion of `a` (Tea) and `b` (Cookies) in successful boxes for this profile.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional inclusion of `c`, `e`, and `f`]
2. Pack `a` (Tea) and `b` (Cookies) as observed in this profile's successful boxes.
3. Seal the box when all required items are added.

## Verification
- Confirm that the `conditional-item-inclusion` skill correctly adds `c`, `e`, and `f` based on order attributes.
- Confirm that `a` and `b` are included in every Profile-09 box regardless of attributes.
- Ensure the box is sealed only when all required items are present.

## Constraints / Guardrails
- This skill relies on the `conditional-item-inclusion` skill for `c`, `e`, and `f` logic.
- `a` and `b` are included by default for this profile, regardless of order attributes.
- Other items (`d`, `x`, `y`) are excluded unless handled by other skills.

## Output
A sealed gift box containing `a`, `b`, and any conditionally included items (`c`, `e`, or `f`) based on the current order's attributes.
