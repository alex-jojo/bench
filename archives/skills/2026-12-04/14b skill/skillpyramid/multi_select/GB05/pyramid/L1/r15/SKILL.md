---
name: multi-select-gb05-r15
description: |
  Gift Packing Skill for Profile-22 with conditional standard item inclusion
---

# Gift Packing Skill for Profile-22

## Purpose
Pack items a, b, d for first-time members with non-birthday orders, while delegating standard gift item logic to a shared conditional inclusion skill.

## When to Use
For profiles with `first_order: true`, `member: true`, and `birthday: false`.

## Inputs / Expected Context
- Order attributes: `first_order`, `member`, `birthday`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker)

## Workflow
1. Pack one unit each of **a**, **b**, and **d**.
2. [reuse skill: conditional-gift-item-inclusion | when: evaluating birthday, gift_wrap, and courier attributes | provides: inclusion of c, e, f based on attribute conditions]
3. Avoid packing **x** (Brand sticker) under the current profile.
4. Seal the box after confirming no extra items are added.

## Verification
- Confirm that item **a**, **b**, and **d** are present
- Confirm that item **x** is not present
- Confirm that the conditional-gift-item-inclusion skill correctly applies rules for items **c**, **e**, and **f**

## Constraints / Guardrails
- Applies only to profiles with `first_order: true`, `member: true`, and `birthday: false`
- Does not handle item **x** inclusion/exclusion logic in this skill
- Must be combined with conditional-gift-item-inclusion for complete packing logic

## Output
A sealed box containing items a, b, d, and any standard gift items (c, e, f) determined by the conditional-gift-item-inclusion skill
