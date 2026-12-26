---
name: multi-select-gb03-r15
description: |
  Gift-Packing Skill for Profile-03 with conditional item inclusion
---

# Gift-Packing Skill for Profile-03

## Purpose
Pack a gift box for Profile-03 customers, including conditional items via delegation and fixed exclusions.

## When to Use
Used when packing gifts for Profile-03 customers, particularly when order attributes like `birthday` or `gift_wrap` are present.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Explicit exclusion of item `x` (Brand sticker).

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional inclusion of c, e, f]
2. Exclude item `x` (Brand sticker) unconditionally.
3. Pack items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) based on unresolved conditions (no constraints confirmed).
4. Seal the box after packing exactly one unit of all required items.

## Verification
- Confirm that item `c` is included when `birthday` is true (via conditional-item-inclusion).
- Confirm that item `e` is included when `gift_wrap` is true (via conditional-item-inclusion).
- Confirm that item `f` is included when `courier` is true (via conditional-item-inclusion).
- Ensure item `x` is excluded.
- Verify that items `a`, `b`, and `d` are packed based on unresolved conditions.

## Constraints / Guardrails
- This skill relies on `conditional-item-inclusion` for items `c`, `e`, and `f`.
- Item `x` is explicitly excluded regardless of other conditions.
- Items `a`, `b`, and `d` are packed without confirmed constraints, relying on prior observations.

## Output
A gift box containing items determined by conditional-item-inclusion (c, e, f), exclusion of x, and unresolved inclusion of a, b, d.
