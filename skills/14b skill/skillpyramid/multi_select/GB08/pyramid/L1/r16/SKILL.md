---
name: multi-select-gb08-r16
description: |
  Provisional Gift-Packing Skill with Courier Cushioning Delegation
---

# Provisional Gift-Packing Skill with Courier Cushioning Delegation

## Purpose
Pack required gift items based on order attributes, delegating courier cushioning to a reusable skill

## When to Use
Triggered when processing gift-packing tasks with specific order attributes (birthday, gift_wrap, courier)

## Inputs / Expected Context
- Order slip with attributes: birthday, gift_wrap, courier
- Shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon)
- Access to reusable skill [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f]

## Workflow
1. Pack `a` (Tea) and `b` (Cookies) as baseline items
2. If `birthday: true`, pack `c` (Birthday card)
3. If `gift_wrap: true`, pack `e` (Decorative ribbon)
4. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f]
5. Seal the box only when all required items are included

## Verification
- Confirm item `c` is present when `birthday: true`
- Confirm item `e` is present when `gift_wrap: true`
- Confirm item `f` is added via the delegated skill when `courier: true`
- Confirm sealing only occurs when all required items are included

## Constraints / Guardrails
- Item `a` and `b` inclusion remains unverified but are currently packed
- Item `e` dependency on `gift_wrap` is untested but currently followed
- Must not directly handle item `f` - use only the delegated skill

## Output
A gift box containing:
- `a` (Tea)
- `b` (Cookies)
- `c` (Birthday card) if `birthday: true`
- `e` (Decorative ribbon) if `gift_wrap: true`
- `f` (Extra cushioning pad) via delegated skill if `courier: true`
