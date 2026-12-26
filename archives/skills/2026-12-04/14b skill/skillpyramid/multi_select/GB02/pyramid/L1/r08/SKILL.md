---
name: multi-select-gb02-r08
description: |
  Provisional Gift-Packing Skill for Profile-03 with Decorative Ribbon/Cushioning Pad Reuse
---

# Provisional Gift-Packing Skill for Profile-03

## Purpose
Pack birthday items (a, b, c) while reusing standardized gift-wrap and courier handling for decorative ribbon (e) and cushioning pad (f).

## When to Use
- When `birthday` is true
- When `member` and `first_order` attributes may influence item inclusion (unconfirmed)
- When gift_wrap or courier attributes require additional packing

## Inputs / Expected Context
- Current order slip with `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` attributes
- Access to shelf items a (Tea), b (Cookies), c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad)

## Workflow
1. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes are true | provides: standardized packing of e and f]
2. Pack one unit each of **a (Tea)**, **b (Cookies)**, and **c (Birthday card)**
3. Seal the box

## Verification
- Confirm e is present if `gift_wrap` is true
- Confirm f is present if `courier` is true
- Ensure a, b, c are included when `birthday` is true
- Verify no other items (d, x, y) are included

## Constraints / Guardrails
- Only applies to birthday orders with `birthday: true`
- a and b inclusion may depend on untested conditions (member, first_order)
- Does not handle non-birthday scenarios or other item rules
- Must be used with the pack-decorative-ribbon-and-cushioning-pad skill for full compliance

## Output
- Exactly one unit each of a, b, c when `birthday: true`
- Exactly one unit of e if `gift_wrap: true`
- Exactly one unit of f if `courier: true`
- No other items in the box
