---
name: multi-select-gb02-r04
description: |
  Provisional Gift-Packing Skill for Profile-14 with Decorative Ribbon Reuse
---

# Provisional Gift-Packing Skill for Profile-14

## Purpose
Pack items for gift orders based on observed attributes, with decorative ribbon packing delegated to a shared atomic capability.

## When to Use
- When handling orders with first_order: true, gift_wrap: true, and membership attributes
- When no evidence exists for exclusion rules of items f, x, or y

## Inputs / Expected Context
- Current order slip with attributes: first_order: true, gift_wrap: true, member: true, birthday: false, courier: false
- Access to shelf items a (Tea), b (Cookies), d (Tasting sample)
- Access to shared skill `pack-decorative-ribbon-and-cushioning-pad`

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** based on observed attributes (first_order: true, gift_wrap: true)
2. [reuse skill: pack-decorative-ribbon-and-cushioning-pad | when: gift_wrap is true | provides: decorative ribbon e]
3. Seal the box after these items are added

## Verification
- Confirm that **a**, **b**, **d** are present in the box
- Confirm that **e** is present in the box when gift_wrap is true (verified by the reused skill)
- Ensure no other items are included

## Constraints / Guardrails
- Only applies to items a, b, d, and e
- Does not handle exclusion rules for items f, x, or y
- Must be used with the `pack-decorative-ribbon-and-cushioning-pad` skill for e

## Output
- Exactly one unit of a (Tea), b (Cookies), d (Tasting sample), and e (Decorative ribbon)
- No other items in the box
