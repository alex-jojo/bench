---
name: multi-select-gb08-r10
description: |
  Packs and seals a gift box for birthday with courier delivery, delegating courier item packing to a reusable skill.
---

# Pack and Seal Gift Box for Birthday with Courier Delivery

## Purpose
Packs essential items for a birthday order with courier delivery, using a reusable courier item packing operation.

## When to Use
When the order is for a birthday, requires courier delivery, and needs items a (Tea), b (Cookies), and f (Extra cushioning pad).

## Inputs / Expected Context
- Order attributes: birthday, courier, gift_wrap, member, first_order
- Current state of the gift box

## Workflow
1. Pack `a` and `b` (always required).
2. Pack `c` (Birthday card) if `birthday` is true.
3. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]
4. Do not pack `d`, `e`, `x`, or `y` (untested or excluded by attributes).
5. Seal the box only after confirming exactly one unit of each required item.

## Verification
- Check the box contains exactly one unit of each required item.
- Ensure no extra items are included (d, e, x, y).
- Confirm sealing occurs only after proper packing.

## Constraints / Guardrails
- Only applies when courier delivery is true.
- Does not handle non-courier delivery scenarios.
- Preserves original logic for birthday and first_order attributes.

## Output
A sealed box containing required items for a birthday order with courier delivery, including a, b, f when applicable.
