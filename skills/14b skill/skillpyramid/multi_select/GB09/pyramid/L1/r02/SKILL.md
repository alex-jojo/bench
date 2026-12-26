---
name: multi-select-gb09-r02
description: |
  Gift-Packing Skill for Profile-06 with courier cushioning delegation
---

# Gift-Packing Skill for Profile-06

## Purpose
Pack items based on customer attributes while delegating courier-specific cushioning to a shared atomic skill.

## When to Use
When processing orders with attributes like `first_order`, `member`, `birthday`, `gift_wrap`, and `courier`.

## Inputs / Expected Context
- Order attributes: `first_order`, `member`, `birthday`, `gift_wrap`, and `courier`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample)

## Workflow
1. Pack `d` (Tasting sample) if `member: true`.
2. Pack `a` (Tea) and `b` (Cookies) if `first_order: true`.
3. Skip `c` (Birthday card) if `birthday: false`.
4. Skip `e` (Decorative ribbon) if `gift_wrap: false`.
5. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier: true | provides: pack item f]
6. Seal the box after packing required items.

## Verification
- Confirm `d` is present when `member: true`
- Confirm `a`/`b` are present when `first_order: true`
- Confirm `c` is absent when `birthday: false`
- Confirm `e` is absent when `gift_wrap: false`
- Confirm `f` is present when `courier: true`

## Constraints / Guardrails
- Only applies to profile-06 orders
- Does not handle item exclusion logic beyond explicitly stated rules
- Relies on shared atomic skill for courier cushioning

## Output
- Box containing required items based on order attributes
- Item `f` (Extra cushioning pad) when `courier: true`
