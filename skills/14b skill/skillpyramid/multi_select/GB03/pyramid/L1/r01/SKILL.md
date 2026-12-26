---
name: multi-select-gb03-r01
description: |
  Skill: Gift Box Packing Policy (Provisional) with conditional inclusion
---

# Gift Box Packing Policy (Provisional)

## Purpose
Pack a gift box with required items based on order attributes, delegating conditional inclusion logic to a shared skill.

## When to Use
Used when packing gift boxes for orders with attributes like `birthday`, `gift_wrap`, or `courier`.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Always-required items `a` (Tea) and `b` (Cookies).

## Workflow
1. Pack `a` (Tea) and `b` (Cookies) first as they are always required.
2. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: conditional item inclusion]
3. Seal the box only when exactly one unit of required items is present (no extras or omissions).

## Verification
- Confirm that `a` and `b` are always included.
- Confirm that the `conditional-item-inclusion` skill correctly includes:
  - `c` (Birthday card) when `birthday` is true.
  - `e` (Decorative ribbon) when `gift_wrap` is true.
  - `f` (Extra cushioning pad) when `courier` is true.
- Ensure no other items are included unless explicitly required by other skills.

## Constraints / Guardrails
- This skill relies on `conditional-item-inclusion` for attribute-based item inclusion.
- Only items `a` and `b` are explicitly required by this skill; all other inclusions are delegated.
- Avoid packing items not specified by `conditional-item-inclusion` or this skill.

## Output
A sealed gift box containing exactly one unit of `a` (Tea), `b` (Cookies), and any conditionally included items from `conditional-item-inclusion`.
