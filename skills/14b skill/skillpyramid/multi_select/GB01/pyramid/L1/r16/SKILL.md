---
name: multi-select-gb01-r16
description: |
  Provisional Gift-Packing Skill with Conditional Item Delegation
---

# Provisional Gift-Packing Skill

## Purpose
Pack gift boxes based on observed order attributes while delegating conditional item inclusion to a reusable atomic skill.

## When to Use
This skill is used when processing gift orders with known attributes (`first_order`, `gift_wrap`, `birthday`) and uncertain default items (`a`, `b`).

## Inputs / Expected Context
- Order attributes: `first_order`, `gift_wrap`, `birthday` (boolean values)
- Access to shelf inventory for items `d`, `a`, `b`
- Reuse of `conditional-item-inclusion` skill for `c`, `e`, `f` handling

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `courier` attributes are true | provides: automatic inclusion of `c`, `e`, or `f`]
2. Pack **`d`** (Tasting sample) if `first_order` is true.
3. Pack **`a`** (Tea) and **`b`** (Cookies) as observed in R16, but verify with additional data.
4. Seal the box only when all required items are included and no extraneous items are present.

## Verification
- Confirm `d` is present if `first_order` is true.
- Confirm `conditional-item-inclusion` ensures `c`, `e`, or `f` are present when their respective attributes are true.
- Ensure no extra copies of any items are added.

## Constraints / Guardrails
- Does not override other packing rules for items not governed by `conditional-item-inclusion`.
- Maintains uncertainty around `a` and `b` inclusion patterns.
- Assumes `courier` attribute is available for `conditional-item-inclusion` even if not explicitly mentioned in this skill.

## Output
A gift box containing:
- `d` if `first_order` is true
- `a` and `b` as per observed patterns
- `c`, `e`, or `f` as determined by `conditional-item-inclusion` based on `birthday`, `gift_wrap`, or `courier` attributes
- No extraneous items
