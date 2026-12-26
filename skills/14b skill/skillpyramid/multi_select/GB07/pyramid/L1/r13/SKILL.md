---
name: multi-select-gb07-r13
description: |
  Gift-Packing Skill for Profile-09 (with conditional-item-pack reuse)
---

# Gift-Packing Skill for Profile-09

## Purpose
Pack items based on order attributes, delegating conditional item packing to a shared atomic capability.

## When to Use
When processing gift boxes for Profile-09 with order attributes that may require birthday cards, decorative ribbons, or cushioning pads.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Ensure no additional items (a, b, d, x, y) are packed.
3. Seal the box when all required items are included (no extra items).

## Verification
- Item c is present only when birthday is true.
- Item e is present only when gift_wrap is true.
- Item f is present only when courier is true.
- No items outside {c, e, f} are present in the box.

## Constraints / Guardrails
- Do not pack items a, b, d, x, y, or extra copies of c, e, f.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of each item (c, e, or f) that matches the true attributes of the order.
