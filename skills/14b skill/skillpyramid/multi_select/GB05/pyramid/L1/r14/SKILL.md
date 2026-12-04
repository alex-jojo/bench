---
name: multi-select-gb05-r14
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift box items based on first_order status and delegate standard conditional item inclusion to a shared atomic skill.

## When to Use
During gift box packing for profile-06 when first_order is true and standard gift items need evaluation.

## Inputs / Expected Context
- Order attributes: `first_order` (true for first purchase)
- Order attributes: `birthday`, `gift_wrap`, `courier` (for standard item checks)
- Shelf items: a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating standard gift items | provides: inclusion of c/e/f based on attributes]
2. Pack `a`, `b`, and `d` if `first_order` is true.  
3. Avoid packing `x` unless another condition (e.g., `member` or `gift_wrap`) applies.  
4. Seal only when all required items are present (per observed success criteria).

## Verification
- Confirm that `a`, `b`, and `d` are present only when `first_order` is true
- Confirm that standard gift items `c`, `e`, and `f` are included only when their respective attribute conditions are met (via reused skill)
- Confirm that `x` is not packed unless explicitly required by other conditions

## Constraints / Guardrails
- This skill only handles items `a`, `b`, `d`, and `x` directly
- Relies on `conditional-gift-item-inclusion` for standard items `c`, `e`, and `f`
- Must be combined with other skills for complete packing logic

## Output
A gift box containing items `a`, `b`, `d` (if first_order is true), plus any standard gift items (`c`, `e`, or `f`) required by attribute conditions
