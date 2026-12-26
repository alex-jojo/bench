---
name: conditional-item-inclusion
description: |
  Atomic skill for conditional item inclusion based on order attributes.
---

# Conditional Item Inclusion

## Purpose
Automatically include specific items in the gift box based on the presence of order attributes: `c` (Birthday card) when `birthday` is true, `e` (Decorative ribbon) when `gift_wrap` is true, and `f` (Extra cushioning pad) when `courier` is true.

## When to Use
This skill is triggered during gift box packing when the order attributes `birthday`, `gift_wrap`, or `courier` are true.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Access to the shelf inventory for items `c`, `e`, and `f`

## Workflow
1. Check if `birthday` is true. If yes, pack one unit of `c` (Birthday card).
2. Check if `gift_wrap` is true. If yes, pack one unit of `e` (Decorative ribbon).
3. Check if `courier` is true. If yes, pack one unit of `f` (Extra cushioning pad).
4. Ensure each item is packed only once, even if multiple conditions are true.

## Verification
- Confirm that `c` is present if `birthday` is true.
- Confirm that `e` is present if `gift_wrap` is true.
- Confirm that `f` is present if `courier` is true.
- Ensure no extra copies of these items are added.

## Constraints / Guardrails
- This skill only handles items `c`, `e`, and `f` and their respective attributes.
- Does not include or exclude items unrelated to the three conditions.
- Does not override other packing rules for items not governed by these attributes.

## Output
A gift box containing exactly one unit of each item (`c`, `e`, or `f`) whose corresponding attribute is true, with no extraneous items.

[reuse skill: conditional-item-inclusion | when: order attributes trigger inclusion | provides: conditional inclusion of c, e, f]
