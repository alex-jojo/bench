---
name: multi-select-gb03-r18
description: |
  Gift-Packing Skill for Profile-22 with conditional item inclusion
---

# Gift-Packing Skill for Profile-22

## Purpose
Pack items a (Tea), b (Cookies), and d (Tasting sample) when `first_order` and `member` are true, while delegating conditional inclusion of other items to a shared skill.

## When to Use
Used for profile-22 orders where `first_order` and `member` are both true, and when evaluating conditional inclusions based on `birthday`, `gift_wrap`, or `courier`.

## Inputs / Expected Context
- Order attributes: `first_order`, `member`, `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.

## Workflow
1. Pack items **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** when `first_order` is true and `member` is true.
2. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: conditional inclusion of c, e, f based on birthday, gift_wrap, courier]
3. Seal the box only after all required items are packed.

## Verification
- Confirm items **a, b, d** are packed when `first_order` and `member` are true.
- Confirm item **c** is included when `birthday` is true (via reuse).
- Confirm item **e** is included when `gift_wrap` is true (via reuse).
- Confirm item **f** is included when `courier` is true (via reuse).
- Ensure no other items are included unless explicitly required by other conditions.

## Constraints / Guardrails
- This skill only handles inclusion of a, b, d based on `first_order` and `member`.
- Conditional inclusions for c, e, f are delegated to `conditional-item-inclusion`.
- Avoid adding untested items unless further evidence confirms their inclusion under other conditions.

## Output
A sealed gift box containing items a, b, d (when applicable) and any conditionally included items from `conditional-item-inclusion`.
