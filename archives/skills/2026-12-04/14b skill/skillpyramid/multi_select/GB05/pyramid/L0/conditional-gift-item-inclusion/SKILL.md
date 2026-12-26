---
name: conditional-gift-item-inclusion
description: |
  Standard gift item inclusion based on order attributes
---

# Conditional Gift Item Inclusion

## Purpose
Determine which standard gift items (c, e, f) should be included in the box based on the order's attribute flags.

## When to Use
During gift box packing when evaluating order attributes for standard item inclusion.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`

## Workflow
[reuse skill: conditional-gift-item-inclusion | when: determining standard gift items | provides: inclusion logic for c, e, f]
1. Check if `birthday` is true → include item `c` (Birthday card)
2. Check if `gift_wrap` is true → include item `e` (Decorative ribbon)
3. Check if `courier` is true → include item `f` (Extra cushioning pad)
4. Only include items explicitly required by their respective attribute conditions

## Verification
- Confirm that item `c` is present only when `birthday` is true
- Confirm that item `e` is present only when `gift_wrap` is true
- Confirm that item `f` is present only when `courier` is true

## Constraints / Guardrails
- This skill only handles items `c`, `e`, and `f`
- Does not handle items like `a`, `b`, `d`, `x`, or `y`
- Must be combined with other skills for complete packing logic

## Output
A list of standard gift items (`c`, `e`, or `f`) that should be included in the box based on the order's attribute flags
