---
name: multi-select-gb03-r16
description: |
  Skill: Gift Box Packing for Profile-23 with conditional item inclusion
---

# Gift Box Packing for Profile-23

## Purpose
Pack a base set of items (a, b, d) while reusing conditional logic for birthday card (c) and decorative ribbon (e) based on order attributes.

## When to Use
Triggered by order profiles requiring base items a (Tea), b (Cookies), and d (Tasting sample), with potential conditional additions based on `birthday` and `gift_wrap` attributes.

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `member`, `first_order`, `courier`.
- Shelf availability of items a, b, d, c, e.

## Workflow
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: order attributes | provides: conditional inclusion of c and e]
2. Pack one unit each of items **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
3. Seal the box immediately after packing these items.

## Verification
- Confirm that `c` is present in the box when `birthday` is true.
- Confirm that `e` is present in the box when `gift_wrap` is true.
- Ensure items **a, b, d** are always included.
- Ensure no extraneous items are included beyond those specified.

## Constraints / Guardrails
- Only applies to items a, b, d, c, e.
- Assumes shelf availability of required items.
- Does not handle other attributes like `first_order` or `courier` beyond their use in conditional inclusion.

## Output
Exactly one unit each of **a, b, d**, plus **c** (if `birthday: true`) and/or **e** (if `gift_wrap: true`), with no other items.
