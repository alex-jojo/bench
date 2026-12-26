---
name: multi-select-gb06-r05
description: |
  Gift-Packing Skill for Profile-06 with conditional item inclusion
---

# Gift-Packing Skill for Profile-06

## Purpose
Pack a gift box for Profile-06 customers with conditional inclusion of items based on order attributes.

## When to Use
When handling an order with `first_order: true` and `member: true` attributes.

## Inputs / Expected Context
- Order slip with `first_order: true` and `member: true`
- Access to shelf items a (Tea), b (Cookies), d (Tasting sample)
- [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]

## Workflow
1. Verify `first_order: true` and `member: true` from order attributes
2. [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]
3. Seal the box with `seal()` only when the box contains exactly items a, b, d

## Verification
Confirm the box contains exactly one unit each of a (Tea), b (Cookies), d (Tasting sample) when both `first_order: true` and `member: true` are confirmed in the order attributes.

## Constraints / Guardrails
- Only applicable when both `first_order: true` and `member: true` are explicitly confirmed
- Does not consider other attributes like birthday, gift_wrap, or courier
- Items c, e, f, x, y are explicitly excluded based on this profile's rules

## Output
A gift box containing exactly one unit each of items a (Tea), b (Cookies), and d (Tasting sample) when both `first_order: true` and `member: true` are detected in the order attributes.
