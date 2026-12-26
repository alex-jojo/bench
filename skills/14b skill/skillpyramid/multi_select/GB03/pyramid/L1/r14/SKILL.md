---
name: multi-select-gb03-r14
description: |
  Provisional Gift-Packing Skill with Conditional Item Inclusion
---

# Provisional Gift-Packing Skill

## Purpose
Pack a gift box based on order attributes using a shared conditional inclusion system for gift_wrap, birthday, and courier, plus specific rules for first_order.

## When to Use
Used when packing gift boxes with known order attributes, particularly when `first_order` is true or `gift_wrap` is true.

## Inputs / Expected Context
- Current order attributes: `first_order`, `gift_wrap`
- Shelf items available for inclusion
- Reuse of `conditional-item-inclusion` skill for `birthday`, `gift_wrap`, `courier` attributes

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: include items based on `birthday`, `gift_wrap`, and `courier`]
2. Pack `a` (Tea), `b` (Cookies), and `d` (Tasting sample) if `first_order` is true.
3. Seal the box once all required items are included.

## Verification
- Confirm that items from `conditional-item-inclusion` are included when their respective attributes are true.
- Confirm that `a`, `b`, and `d` are included when `first_order` is true.
- Ensure no extra items are packed beyond these conditions.

## Constraints / Guardrails
- Only `conditional-item-inclusion` handles `birthday`, `gift_wrap`, and `courier` attributes.
- `first_order` logic remains local to this skill.
- Do not include items not specified by these conditions.

## Output
A gift box containing items from `conditional-item-inclusion` and `a`, `b`, `d` if `first_order` is true.
