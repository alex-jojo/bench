---
name: multi-select-gb01-r15
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional)

## Purpose
Pack gift boxes for courier deliveries with tea, cookies, and cushioning, while reusing standardized conditional item inclusion logic for courier-specific items.

## When to Use
This skill is triggered when packing gift boxes for courier delivery (courier: true) with no other order attributes (birthday, gift_wrap, member, first_order) present.

## Inputs / Expected Context
- Order attributes: `courier` (true), `birthday` (false), `gift_wrap` (false)
- Shelf inventory containing items a (Tea), b (Cookies), f (Extra cushioning pad)
- Access to the `conditional-item-inclusion` skill for standardized item inclusion

## Workflow
1. When `courier` is true, pack one unit each of **a** (Tea) and **b** (Cookies).
2. [reuse skill: conditional-item-inclusion | when: courier is true | provides: standard cushioning inclusion]
3. Seal the box only when it contains exactly one unit of **a**, **b**, and **f** and no other items.

## Verification
- Confirm **a** and **b** are present when `courier` is true.
- Confirm **f** is included via the reused conditional-item-inclusion skill.
- Ensure **d** (Tasting sample) is excluded as per historical failure in R15.

## Constraints / Guardrails
- Only applies to observed condition (`courier`: true, others false)
- Does not handle `birthday`, `gift_wrap`, or other attributes
- Does not override standardized item inclusion logic for `f`

## Output
A gift box containing exactly one unit of **a**, **b**, and **f** with no extraneous items, sealed when requirements are met.
