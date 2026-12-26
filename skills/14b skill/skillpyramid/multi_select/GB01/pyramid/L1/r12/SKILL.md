---
name: multi-select-gb01-r12
description: |
  Skill: Gift Box Packing Policy (Provisional) with conditional item inclusion delegation
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack gift boxes according to observed rules for specific items, delegating conditional inclusion of `c`, `e`, and `f` to a shared atomic capability.

## When to Use
This skill is used when packing gift boxes based on order attributes and observed inclusion patterns from R12.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier` (boolean values)
- Shelf inventory for all items (`a`-`y`)
- Access to the `conditional-item-inclusion` skill

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: automatic inclusion of `c`, `e`, and `f` based on `birthday`, `gift_wrap`, and `courier`]
2. Check if `first_order` and `member` are both true. If yes, pack one unit each of `a` (Tea) and `b` (Cookies).
3. Check if `gift_wrap` is true. If yes, pack one unit of `d` (Tasting sample) in addition to the conditional inclusion from step 1.
4. Pack items in any order, ensuring each required item is added once.
5. Seal the box only when all required items are present and no unneeded items are included.

## Verification
- Confirm that `c` is present if `birthday` is true (via `conditional-item-inclusion`)
- Confirm that `e` is present if `gift_wrap` is true (via `conditional-item-inclusion`)
- Confirm that `f` is present if `courier` is true (via `conditional-item-inclusion`)
- Confirm that `a` and `b` are present if `first_order: true` and `member: true`
- Confirm that `d` is present if `gift_wrap: true`
- Ensure no extra copies of any items are added

## Constraints / Guardrails
- Delegates only the conditional inclusion of `c`, `e`, and `f` to `conditional-item-inclusion`
- Retains explicit rules for `a`, `b`, and `d` not covered by the shared capability
- Does not override other packing rules for items not governed by these attributes
- Maintains unresolved uncertainty about untested possibilities

## Output
A gift box containing:
- `c` (Birthday card) if `birthday: true`
- `e` (Decorative ribbon) if `gift_wrap: true`
- `f` (Extra cushioning pad) if `courier: true`
- `a` (Tea) and `b` (Cookies) if `first_order: true` and `member: true`
- `d` (Tasting sample) if `gift_wrap: true`
With no extraneous items and exactly one unit of each required item.
