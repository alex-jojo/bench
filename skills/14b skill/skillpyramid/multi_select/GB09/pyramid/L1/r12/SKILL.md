---
name: multi-select-gb09-r12
description: |
  Provisional Gift-Packing Skill with Courier Cushioning Reuse
---

# Provisional Gift-Packing Skill with Courier Cushioning Reuse

## Purpose
Pack gift items for member customers with prior orders, including optional courier cushioning via reuse.

## When to Use
When processing orders with `member: true` and `first_order: false` (tested profile).

## Inputs / Expected Context
- Order attributes: `member`, `first_order`, and `courier` flags.
- Shelf items: a (Tea), b (Cookies), d (Tasting sample).

## Workflow
1. Pack **a**, **b**, and **d** (Tea, Cookies, Tasting sample) when `member: true` and `first_order: false`.
2. Avoid **x** (Brand sticker) under these conditions.
3. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f]
4. Seal the box **only** when exactly one unit of **a**, **b**, and **d** are present, with **f** included if `courier: true`.

## Verification
- Confirm **a**, **b**, and **d** are present when `member: true` and `first_order: false`.
- Ensure **x** is excluded under these conditions.
- Verify **f** is present if `courier: true` (via reuse) and absent if `courier: false`.

## Constraints / Guardrails
- Applies only to `member: true`, `first_order: false` profile.
- Does not handle `birthday`, `gift_wrap`, or other item rules.
- Relies on external reuse for courier-specific cushioning (item f).

## Output
- Box containing **a**, **b**, **d** (and **f** if `courier: true`) with no extraneous items.
