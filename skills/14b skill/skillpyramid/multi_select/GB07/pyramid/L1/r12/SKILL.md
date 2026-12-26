---
name: multi-select-gb07-r12
description: |
  Gift-Packing Skill (Profile-01) with conditional item reuse
---

# Gift-Packing Skill (Profile-01)

## Purpose
Pack required items a (Tea) and b (Cookies) while delegating conditional items c, e, and f to a shared atomic skill based on order attributes.

## When to Use
When order requires items a and b, and may require c, e, or f based on attributes `birthday`, `gift_wrap`, or `courier`.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. Pack one unit of **a (Tea)** and **b (Cookies)**.
2. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
3. Seal the box only when it contains exactly the required items (a, b, and any conditionally added c, e, or f).

## Verification
- **a (Tea)** and **b (Cookies)** are always present.
- **c (Birthday card)**, **e (Decorative ribbon)**, and **f (Extra cushioning pad)** are present only when their respective attributes are true (verified by the `conditional-item-pack` skill).
- No other items (d, x, y, etc.) are included.

## Constraints / Guardrails
- Only pack a and b directly; all other items must be handled by the `conditional-item-pack` skill.
- Do not add extra copies of any item.
- Seal only when exactly the required items are present.

## Output
A box containing exactly one unit of **a (Tea)**, **b (Cookies)**, and any of **c, e, or f** based on true order attributes.
