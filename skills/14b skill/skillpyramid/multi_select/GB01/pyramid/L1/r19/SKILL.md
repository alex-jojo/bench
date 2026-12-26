---
name: multi-select-gb01-r19
description: |
  Gift-Packing Skill (Profile-03) with conditional item inclusion
---

# Gift-Packing Skill (Profile-03)

## Purpose
Pack a gift box with required items and conditionally include items based on order attributes.

## When to Use
Used for gift box packing when order attributes like `birthday`, `gift_wrap`, or `courier` are present.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory for items `a`, `b`, `c`, `e`, `f`
- Access to the `conditional-item-inclusion` skill

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** regardless of order attributes.
2. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `courier` is true | provides: conditional inclusion of `c`, `e`, `f`]
3. Seal the box only when it contains exactly one unit of **a**, **b**, and any conditionally included items (`c`, `e`, or `f`).

## Verification
- Confirm **a** and **b** are always present.
- Confirm **c** is present if `birthday` is true.
- Confirm **e** is present if `gift_wrap` is true.
- Confirm **f** is present if `courier` is true.
- Ensure no extra copies of any items are added.

## Constraints / Guardrails
- Does not override other packing rules for items not governed by these attributes.
- Assumes `conditional-item-inclusion` correctly handles `c`, `e`, and `f` based on their respective attributes.

## Output
A gift box containing exactly one unit of **a**, **b**, and any of `c`, `e`, or `f` whose corresponding attribute is true, with no extraneous items.
