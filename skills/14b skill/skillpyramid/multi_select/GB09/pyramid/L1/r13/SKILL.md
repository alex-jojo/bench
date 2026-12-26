---
name: multi-select-gb09-r13
description: |
  Provisional Gift-Packing Skill with Courier Cushioning
---

# Provisional Gift-Packing Skill with Courier Cushioning

## Purpose
Pack gift items according to R13 rules for birthday orders, including automatic inclusion of extra cushioning pad when courier delivery is requested.

## When to Use
When processing orders with `birthday=true` and any combination of other attributes (member, first_order, gift_wrap, courier).

## Inputs / Expected Context
- Order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), d (Tasting sample), f (Extra cushioning pad)

## Workflow
1. Pack one unit each of **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** when `birthday=true`.
2. [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier=true | provides: pack item f]
3. Seal the box with `seal()`.

## Verification
- Confirm **a, b, d** are present when `birthday=true`.
- Confirm **f** is present when `courier=true` (via reuse).
- Ensure no other items are included unless explicitly required by other rules.

## Constraints / Guardrails
- **c (Birthday card)** is explicitly excluded in this profile despite `birthday=true`.
- **e, x, y** items are not included unless new conditions are defined.
- This rule applies only to the observed profile (`birthday=true, member=true, first_order=false, gift_wrap=false, courier=false`) and extends to courier delivery scenarios.

## Output
- A sealed gift box containing:
  - a (Tea), b (Cookies), d (Tasting sample) when `birthday=true`
  - f (Extra cushioning pad) when `courier=true`
