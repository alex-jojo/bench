---
name: multi-select-gb07-r06
description: |
  Provisional Gift-Packing Skill with Conditional Item Reuse
---

# Provisional Gift-Packing Skill with Conditional Item Reuse

## Purpose
Pack gift box with conditional items (c, e, f) via reuse and resolve uncertain items (a, d, x, y) based on order attributes.

## When to Use
When order attributes (birthday, gift_wrap, courier, member, first_order) are present and require conditional item inclusion.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool), member (bool), first_order (bool)

## Workflow
[reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Check if member is true. If yes, pack item x (Brand sticker) and y (Coaster) once each.
3. Check if first_order is true. If yes, pack item d (Tasting sample) once.
4. Uncertain items (a, d, x, y) may require further data to confirm conditions.
5. Seal the box only when all required items are included (per observed conditions).

## Verification
- Items c, e, f are present only when their respective attributes are true (via reuse).
- Items x and y are present only when member is true.
- Item d is present only when first_order is true.
- No unneeded items or extra copies.

## Constraints / Guardrails
- Do not pack items a, b, or extra copies of any item.
- Only one unit of each required item is allowed.
- Do not assume conditions for unresolved items (a, d, x, y) without explicit evidence.

## Output
A box containing exactly one unit of each item (c, e, f, x, y, or d) that matches the true attributes of the order.
