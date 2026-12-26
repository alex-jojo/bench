---
name: multi-select-gb08-r18
description: |
  Gift-Packing Skill for Profile-13 with courier cushioning delegation
---

# Gift-Packing Skill for Profile-13

## Purpose
Pack gift items for Profile-13 customers, with explicit reuse of shared courier cushioning logic.

## When to Use
Triggered for Profile-13 gift-packing scenarios with known conditions from R18.

## Inputs / Expected Context
- Order slip attributes: birthday, first_order, gift_wrap, courier
- Shelf access to items a (Tea), b (Cookies), e (Decorative ribbon)
- Reuse reference to [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: include item f]

## Workflow
1. Pack one unit of `a` (Tea) and `b` (Cookies) if `birthday` is true and `first_order` is true.
2. Pack one unit of `e` (Decorative ribbon) if `gift_wrap` is true.
3. Check if `courier` is true. If yes, [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: include item f].
4. Seal the box after adding these items.

## Verification
- Confirm box contains `a`, `b`, `e` (when applicable) and `f` (when courier: true).
- Ensure no extraneous items are included.

## Constraints / Guardrails
- Only applies to Profile-13 scenarios observed in R18
- Delegates courier cushioning logic to dedicated shared skill
- Does not consider membership or other attributes beyond explicit rules

## Output
A gift box containing:
- Tea and Cookies (when birthday and first_order are true)
- Decorative ribbon (when gift_wrap is true)
- Extra cushioning pad (when courier is true)
