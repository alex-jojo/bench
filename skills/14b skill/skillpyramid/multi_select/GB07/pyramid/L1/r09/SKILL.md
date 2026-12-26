---
name: multi-select-gb07-r09
description: |
  Gift-Packing Skill for Profile-22 with conditional item delegation
---

# Gift-Packing Skill for Profile-22

## Purpose
Pack items a (Tea) and b (Cookies) for first-time orders, and delegate conditional items (c, e, f) using a shared capability based on order attributes.

## When to Use
When processing orders for Profile-22 where `first_order` is true or other attributes (birthday, gift_wrap, courier) require conditional items.

## Inputs / Expected Context
Order slip with attributes: `first_order` (bool), `courier` (bool), and potentially `birthday` (bool), `gift_wrap` (bool)

## Workflow
1. If `first_order` is true, pack **a (Tea)** and **b (Cookies)**.
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Avoid packing **d (Tasting sample)**.
4. Seal the box after packing exactly one unit of each required item.

## Verification
- **a (Tea)** and **b (Cookies)** are present only when `first_order` is true.
- **d (Tasting sample)** is never packed.
- Items **c, e, f** follow the rules defined in the `conditional-item-pack` skill.

## Constraints / Guardrails
- Do not pack items **d, x, y** or extra copies of any item.
- Only one unit of each required item is allowed.
- Ensure `conditional-item-pack` is called only when relevant attributes (birthday, gift_wrap, courier) are true.

## Output
A box containing exactly one unit of **a (Tea)** and **b (Cookies)** (if `first_order` is true), plus any items **c, e, or f** as determined by the `conditional-item-pack` skill based on order attributes.
