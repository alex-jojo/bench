---
name: multi-select-gb02-r15
description: |
  Gift-Packing Skill for Profile-02 with reusable ribbon/cushioning logic
---

# Gift-Packing Skill for Profile-02

## Purpose
Pack mandatory items (a, b) and delegate ribbon/cushioning decisions to a reusable subskill.

## When to Use
- When processing orders for Profile-02 with known `birthday=false`, `member=true`, and `first_order=false`

## Inputs / Expected Context
- Order slip with `birthday=false`, `member=true`, `first_order=false`
- Shelf items a (Tea), b (Cookies), e (Decorative ribbon), f (Extra cushioning pad)

## Workflow
1. Pack **a (Tea)** and **b (Cookies)** first (each earns 1 point on first successful pack).
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap or courier attributes | provides: conditional packing of e and f]
3. Do not pack **c (Birthday card)** if `birthday` is false.
4. Avoid packing **d, x, y** unless additional conditions (not observed in R15) apply.
5. Seal the box only when it contains **exactly one unit of a and b**, and any required e/f based on order attributes.

## Verification
- Confirm **a** and **b** are packed and rewarded 1 point each
- Confirm **e** is present if `gift_wrap=true`
- Confirm **f** is present if `courier=true`
- Ensure no unneeded items (c, d, x, y) are included

## Constraints / Guardrails
- Only applies to items a, b, e, f
- Requires valid order attributes for ribbon/cushioning logic
- Must be used with `birthday=false` and `member=true` context

## Output
- Exactly one unit of a (Tea) and b (Cookies)
- Optional e (Decorative ribbon) if `gift_wrap=true`
- Optional f (Extra cushioning pad) if `courier=true`
- No other items in the box
