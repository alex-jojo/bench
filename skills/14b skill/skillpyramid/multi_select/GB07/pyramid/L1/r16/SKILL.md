---
name: multi-select-gb07-r16
description: |
  Gift-Packing Skill (Profile-17) with conditional item delegation via shared capability
---

# Gift-Packing Skill (Profile-17)

## Purpose
Pack gift box with conditional items based on order attributes, delegating item c, e, and f logic to the shared conditional-item-pack skill while avoiding unneeded items like coaster (y).

## When to Use
When processing gift orders with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Inputs / Expected Context
Order slip with attributes: birthday, gift_wrap, courier; shelf inventory with items a-f, x, y

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Ensure item y (Coaster) is not packed (unneeded item)
3. Seal only when all required items are included (based on order attributes)

## Verification
- Item c is present only when birthday is true (via conditional-item-pack)
- Item e is present only when gift_wrap is true (via conditional-item-pack)
- Item f is present only when courier is true (via conditional-item-pack)
- Item y is absent from the box

## Constraints / Guardrails
- Do not pack items a, b, d, x, y, or extra copies of c, e, f
- Only one unit of each required item is allowed
- Must explicitly avoid item y (Coaster) even if accidentally packed

## Output
A box containing exactly one unit of each item (c, e, or f) that matches the true attributes of the order, with item y explicitly excluded
