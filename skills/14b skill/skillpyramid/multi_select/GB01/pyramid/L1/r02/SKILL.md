---
name: multi-select-gb01-r02
description: |
  Skill: Gift Box Packing Policy (Profile-21) with conditional item inclusion delegation
---

# Gift Box Packing Policy (Profile-21)

## Purpose
Pack a gift box according to specific customer attributes and order details, delegating conditional item inclusion to a shared atomic capability.

## When to Use
This skill is used when preparing a gift box for an order with known attributes (`birthday`, `first_order`, `courier`, `gift_wrap`).

## Inputs / Expected Context
- Order attributes: `birthday`, `first_order`, `courier`, `gift_wrap` (boolean values)
- Shelf inventory for items `a` (Tea), `b` (Cookies), `c` (Birthday card), `f` (Extra cushioning pad)
- Access to the `conditional-item-inclusion` skill for handling `c`, `e`, and `f` based on attributes

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes | provides: conditional item inclusion]
2. Pack `b` (Cookies) and `a` (Tea) if `first_order` is true (tentative).
3. Seal the box after adding all required items.

## Verification
- Confirm that `conditional-item-inclusion` has added `c` (if `birthday` is true), `e` (if `gift_wrap` is true), and `f` (if `courier` is true).
- Confirm that `b` and `a` are present if `first_order` is true (tentative).
- Ensure no extraneous items are included beyond those governed by the reuse and tentative rules.

## Constraints / Guardrails
- Relies on `conditional-item-inclusion` for handling `c`, `e`, and `f` based on `birthday`, `gift_wrap`, and `courier` attributes.
- `b` and `a` inclusion remains tentative and unverified beyond the single example in R02.
- Does not include items `d`, `x`, or `y` unless explicitly required by other rules.

## Output
A gift box containing:
- `c` (Birthday card) if `birthday` is true
- `e` (Decorative ribbon) if `gift_wrap` is true
- `f` (Extra cushioning pad) if `courier` is true
- `b` (Cookies) and `a` (Tea) if `first_order` is true (tentative)
