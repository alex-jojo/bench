---
name: multi-select-gb01-r01
description: |
  Provisional Skill for Gift Box Packing with Conditional Inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box with items a (Tea) and b (Cookies) based on observed patterns, while reusing conditional logic for items c, e, and f based on order attributes.

## When to Use
This skill applies when packing a gift box for an order with attributes: `birthday: false`, `member: true`, `first_order: false`, `gift_wrap: false`, `courier: true` (as observed in case R01).

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory containing items a, b, c, e, f
- Confirmed inclusion of items a and b in this specific case (R01)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes `birthday`, `gift_wrap`, or `courier` are true | provides: conditional inclusion of items `c`, `e`, and `f` based on their respective attributes]
2. Pack **a** (Tea) and **b** (Cookies) as observed in this case (R01), though their inclusion may depend on other untested attributes.
3. Seal the box when exactly one unit of each required item is present, with no extraneous items.

## Verification
- Confirm that items a and b are included as observed in case R01.
- Confirm that the conditional-item-inclusion skill properly handles items c, e, and f based on their respective attributes.
- Ensure no extra copies of any items are added and the box contains exactly one unit of each required item.

## Constraints / Guardrails
- This skill only explicitly handles items a and b based on limited data.
- Relies on the conditional-item-inclusion skill for items c, e, and f.
- Does not override or conflict with the conditional-item-inclusion skill's logic.

## Output
A gift box containing items a (Tea), b (Cookies), and any conditionally included items (c, e, or f) based on the order attributes, with exactly one unit of each required item and no extraneous items.
