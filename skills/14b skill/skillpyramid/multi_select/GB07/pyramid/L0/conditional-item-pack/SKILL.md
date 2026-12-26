---
name: conditional-item-pack
description: |
  Pack items c, e, and f based on order attributes
---

# Conditional Item Packing

## Purpose
Pack item c (Birthday card) when birthday is true, item e (Decorative ribbon) when gift_wrap is true, and item f (Extra cushioning pad) when courier is true.

## When to Use
When order attributes birthday, gift_wrap, or courier are true.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
[reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
1. Check if birthday is true. If yes, pack item c.
2. Check if gift_wrap is true. If yes, pack item e.
3. Check if courier is true. If yes, pack item f.
4. Seal the box when all required items are included (no extra items).

## Verification
- Item c is present only when birthday is true.
- Item e is present only when gift_wrap is true.
- Item f is present only when courier is true.

## Constraints / Guardrails
- Do not pack items a, b, d, x, y, or extra copies of c, e, f.
- Only one unit of each required item is allowed.

## Output
A box containing exactly one unit of each item (c, e, or f) that matches the true attributes of the order.
