---
name: multi-select-gb03-r20
description: |
  Provisional Skill for Gift Packing (Profile-06) with conditional item inclusion delegation
---

# Provisional Skill for Gift Packing (Profile-06)

## Purpose
Pack a gift box with items a (Tea), b (Cookies), and d (Tasting sample) under specific customer conditions, delegating conditional inclusion of other items to a shared skill.

## When to Use
Used when packing gifts for customers with `member: true` and `first_order: true`, while leveraging a shared skill for conditional inclusion of other items based on order attributes.

## Inputs / Expected Context
- Current order attributes: `member`, `first_order`, `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.

## Workflow
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** if `member: true` and `first_order: true` (as in R20).
2. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional inclusion of c, e, f]
3. Seal the box after packing exactly one unit of each required item.

## Verification
- Confirm that **a**, **b**, and **d** are included when `member: true` and `first_order: true`.
- Confirm that the shared skill `conditional-item-inclusion` is called to handle conditional inclusion of **c**, **e**, and **f** based on `birthday`, `gift_wrap`, and `courier`.
- Ensure no other items are included unless explicitly required by other conditions.

## Constraints / Guardrails
- This skill only handles inclusion of **a**, **b**, and **d** based on `member` and `first_order`.
- Conditional inclusion of **c**, **e**, and **f** is delegated to the `conditional-item-inclusion` skill.
- Items not specified by these conditions are not included unless handled by other skills.

## Output
A gift box containing **a**, **b**, **d** (when applicable) and any items conditionally included via the `conditional-item-inclusion` skill.
