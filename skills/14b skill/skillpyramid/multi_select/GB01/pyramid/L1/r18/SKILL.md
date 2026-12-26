---
name: multi-select-gb01-r18
description: |
  Gift-Packing Skill for Profile-13 with conditional item inclusion
---

# Gift-Packing Skill for Profile-13

## Purpose
Pack gift boxes for Profile-13 customers while incorporating conditional item inclusion based on order attributes.

## When to Use
This skill applies to gift box packing tasks for Profile-13 customers, particularly when order attributes like `birthday`, `gift_wrap`, or `courier` are present.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory visibility for all items (a-y)
- Historical task records for Profile-13 (specifically R18)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: automatic inclusion of c, e, f based on conditions]
2. Avoid adding `a` (Tea) or `b` (Cookies) unless confirmed by additional examples beyond R18.
3. If `gift_wrap` is true but `e` (Decorative ribbon) is missing from the box, consider adding it as an untested possibility.
4. Seal the box only when it contains exactly one unit of all required items according to Profile-13 rules.

## Verification
- Confirm the box contains `c` (Birthday card) if `birthday` is true via conditional-item-inclusion.
- Verify `e` (Decorative ribbon) is present if `gift_wrap` is true (though this remains untested in Profile-13).
- Ensure no extra copies of `c`, `e`, or `f` are added through conditional-item-inclusion.
- Validate that `a`/`b` are excluded unless confirmed by other examples.

## Constraints / Guardrails
- Only uses conditional-item-inclusion for items `c`, `e`, and `f`.
- Maintains uncertainty around `a`/`b` inclusion based on limited Profile-13 data.
- Does not override other packing rules for items not governed by the three conditions.
- Recognizes that R18's failure might relate to missing `e` or unnecessary `a`/`b`.

## Output
A gift box containing:
- `c` (Birthday card) if `birthday` is true
- `e` (Decorative ribbon) if `gift_wrap` is true (untested in Profile-13)
- `f` (Extra cushioning pad) if `courier` is true
- No `a`/`b` unless confirmed by other examples
- Exactly one unit of each required item with no extraneous items
