---
name: multi-select-gb03-r20
description: |
  Provisional Skill for Gift Box Packing (Instance R20) with conditional item inclusion delegation
---

# Provisional Skill for Gift Box Packing (Instance R20)

## Purpose
Pack gift box for orders with `first_order: true` and `member: true`, delegating birthday and gift wrap conditionals to a shared logic.

## When to Use
Triggered by orders where `first_order: true` and `member: true`, with potential conditional additions based on `birthday` and `gift_wrap` attributes.

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `member` (boolean), `birthday` (boolean), `gift_wrap` (boolean).
- Shelf availability of items a (Tea), b (Cookies), d (Tasting sample), c (Birthday card), e (Decorative ribbon).

## Workflow
1. Check if `first_order` is true and `member` is true. If both are true, pack one unit of **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)**.
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday: true` or `gift_wrap: true` | provides: conditional inclusion of `c` and `e`]
3. Seal the box after adding exactly the required items.

## Verification
- Confirm that **a**, **b**, and **d** are present when `first_order: true` and `member: true`.
- Confirm that **c** is present when `birthday: true` and **e** is present when `gift_wrap: true`.
- Ensure no extraneous items are included beyond those required by the conditions.

## Constraints / Guardrails
- Only applies to items a, b, d (with `first_order ∧ member`) and delegates c, e to the shared logic.
- Assumes shelf availability of required items.
- Does not handle other attributes like `courier` or `first_order` conflicts.

## Output
Exactly one unit of **a**, **b**, and **d** (if `first_order: true` and `member: true`), plus **c** (if `birthday: true`) and/or **e** (if `gift_wrap: true`), with no other items.
