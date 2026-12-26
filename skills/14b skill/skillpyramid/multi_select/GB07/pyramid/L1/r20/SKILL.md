---
name: multi-select-gb07-r20
description: |
  Conditional Gift Packing with Reuse
---

# Conditional Gift Packing with Reuse

## Purpose
Pack items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) by delegating to the shared conditional-item-pack skill, which handles all three based on order attributes.

## When to Use
When order attributes birthday, gift_wrap, or courier are true, requiring items c, e, or f.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Seal the box after required items are added (no extra items).

## Verification
- Item c is present only when birthday is true.
- Item e is present only when gift_wrap is true.
- Item f is present only when courier is true.

## Constraints / Guardrails
- Do not pack items a, b, d, x, y, or extra copies of c, e, f.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of each item (c, e, or f) that matches the true attributes of the order.
