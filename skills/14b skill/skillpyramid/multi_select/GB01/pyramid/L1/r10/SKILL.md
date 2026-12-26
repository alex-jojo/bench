---
name: multi-select-gb01-r10
description: |
  Gift-Packing Skill (Provisional) with conditional item delegation
---

# Gift-Packing Skill (Provisional)

## Purpose
Pack a gift box with conditional items based on order attributes, delegating standard conditionals to the `conditional-item-inclusion` skill while handling unresolved cases for `a` (Tea) and `b` (Cookies).

## When to Use
Triggered during gift box packing when order attributes `birthday`, `gift_wrap`, or `courier` are true, or when resolving uncertain item inclusions for `a` and `b`.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory for items `a`, `b`, `c`, `e`, `f`
- Access to the `conditional-item-inclusion` skill for standard conditionals

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes | provides: conditional item inclusion]
2. If `gift_wrap` is true, tentatively include `a` (Tea) and `b` (Cookies) (requires further validation).
3. Seal the box with `seal()` once all required items are included.

## Verification
- Confirm that `c`, `e`, and `f` are included according to the `conditional-item-inclusion` skill.
- Confirm that `a` and `b` are included if `gift_wrap` is true (tentative).
- Ensure no extraneous items are added beyond these rules.

## Constraints / Guardrails
- The `conditional-item-inclusion` skill handles only `c`, `e`, and `f`; this skill retains responsibility for `a` and `b`.
- The inclusion of `a` and `b` remains under validation and may require additional rules.
- Does not override other packing rules outside the scope of this skill.

## Output
A gift box containing:
- `c`, `e`, and/or `f` as dictated by the `conditional-item-inclusion` skill
- `a` and/or `b` if `gift_wrap` is true (tentative)
- No extraneous items
