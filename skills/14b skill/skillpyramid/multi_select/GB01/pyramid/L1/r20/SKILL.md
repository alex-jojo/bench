---
name: multi-select-gb01-r20
description: |
  Skill: Gift Box Packing Policy (Provisional) with conditional item inclusion
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack gift boxes for first-time orders, including mandatory items and conditional additions based on order attributes.

## When to Use
This skill applies when processing an order with `first_order=true` and/or `courier=true`.

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `courier` (boolean)
- Shelf inventory containing items a (Tea), b (Cookies), and f (Extra cushioning pad)
- Access to the `conditional-item-inclusion` skill for courier-related items

## Workflow
1. If `first_order` is true, pack one unit of **Tea (a)** and one unit of **Cookies (b)**.
2. [reuse skill: conditional-item-inclusion | when: `courier=true` | provides: "Adds `f` (Extra cushioning pad) for courier delivery"]
3. Seal the box after adding required items. Do not add duplicates or unrelated items.

## Verification
- Confirm **Tea (a)** and **Cookies (b)** are present if `first_order=true`.
- Confirm **Extra cushioning pad (f)** is present if `courier=true`.
- Ensure no extraneous items are added beyond those governed by the conditions.

## Constraints / Guardrails
- Only applies to `first_order` and `courier` attributes; does not handle `birthday` or `gift_wrap`.
- Does not override rules for items not governed by these conditions.
- Assumes `conditional-item-inclusion` correctly handles `courier=true` logic.

## Output
A gift box containing **Tea (a)**, **Cookies (b)** (if `first_order=true`) and **Extra cushioning pad (f)** (if `courier=true`), sealed with no duplicates.
