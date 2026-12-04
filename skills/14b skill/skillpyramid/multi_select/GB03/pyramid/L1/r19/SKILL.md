---
name: multi-select-gb03-r19
description: |
  Provisional Gift-Packing Skill with Conditional Item Inclusion (Delegates Birthday/Ribbon Logic)
---

# Provisional Gift-Packing Skill with Conditional Item Inclusion

## Purpose
Provisionally pack gift items based on order attributes, delegating conditional inclusion of `c` (Birthday card) and `e` (Decorative ribbon) to a reusable logic component.

## When to Use
Triggered by gift-packing tasks with order attributes like `birthday`, `gift_wrap`, `courier`, or `first_order`.

## Inputs / Expected Context
- Order attributes: `birthday` (boolean), `gift_wrap` (boolean), `courier` (boolean), `first_order` (boolean).
- Shelf availability of items `c`, `e`, `f`, `y`, `d`, `a`, `b`, `x`.
- Reuse of `conditional-inclusion-birthday-ribbon` logic for `c` and `e`.

## Workflow
1. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` and `e`]
2. If `courier` is true, pack one unit of `f` (Extra cushioning pad).
3. Avoid packing `y` (Coaster) when `gift_wrap` is true (observed as unneeded in R19).
4. Do not assume other items (`d`, `a`, `b`, `x`) are required unless further evidence links them to attributes.

## Verification
- Confirm `c` is present when `birthday` is true (via reused logic).
- Confirm `e` is present when `gift_wrap` is true (via reused logic).
- Confirm `f` is present when `courier` is true.
- Ensure `y` is excluded when `gift_wrap` is true.
- Validate no extraneous items are included beyond explicitly handled rules.

## Constraints / Guardrails
- Only applies to items `c`, `e`, `f`, and `y` explicitly mentioned in rules.
- Does not handle `d`, `a`, `b`, or `x` unless further evidence is available.
- Assumes shelf availability of required items.
- Does not account for `first_order` or member status in this version.

## Output
Exactly one unit of `c` (if `birthday`: true) and/or `e` (if `gift_wrap`: true), plus `f` (if `courier`: true), with no extraneous items.
