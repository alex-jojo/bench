---
name: multi-select-gb07-r02
description: |
  Skill: Gift Box Packing Policy (Profile-11) with conditional-item-pack reuse
---

# Gift Box Packing Policy (Profile-11)

## Purpose
Pack items based on order attributes and observed inclusions for profile-11, delegating conditional item packing to a shared atomic skill.

## When to Use
When processing orders for profile-11 with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** as observed in R02 (no attribute-based rule confirmed).
3. Seal the box when all required items are included (no extra items).

## Verification
- Items **c, e, f** are present only when their respective attributes (birthday, gift_wrap, courier) are true.
- Items **a, b, d** are present as observed in R02 (no attribute-based rule confirmed).
- No unneeded items are included.

## Constraints / Guardrails
- Do not pack items **x (Brand sticker)**, **y (Coaster)**, or extra copies of any item.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of each item (c, e, f, a, b, d) that matches the true attributes of the order and observed inclusions for profile-11.
