---
name: multi-select-gb07-r03
description: |
  Gift-Packing Skill (Profile-21) with conditional item delegation
---

# Gift-Packing Skill (Profile-21)

## Purpose
Pack items a (Tea) and b (Cookies) when `first_order` is true, and delegate conditional packing of items c, e, and f to the [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions].

## When to Use
When `first_order` is true and/or order attributes birthday, gift_wrap, or courier are true.

## Inputs / Expected Context
Order slip with attributes: `first_order` (bool), `birthday` (bool), `gift_wrap` (bool), `courier` (bool)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** if `first_order` is true.
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Seal the box after packing exactly one unit of each required item.

## Verification
- Items a and b are present only when `first_order` is true.
- Items c, e, and f are present only when their respective conditions (birthday, gift_wrap, courier) are true.
- No extra items (d, x, y) are packed.

## Constraints / Guardrails
- Do not pack items d, x, y, or extra copies of a, b, c, e, f.
- Only one unit of each required item is allowed.
- The [reuse skill: conditional-item-pack] must be called exactly once after packing a and b.

## Output
A box containing exactly one unit of each item (a, b, c, e, or f) that matches the true attributes of the order.
