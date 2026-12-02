---
name: multi-select-gb08-r11
description: |
  Pack and seal gift box based on order attributes with courier delivery logic
---

# Pack and Seal Gift Box Based on Order Attributes

## Purpose
Packs and seals a gift box according to order attributes, using reusable courier delivery logic for essential items.

## When to Use
When courier delivery is true and the task requires packing items a (Tea), b (Cookies), and f (Extra cushioning pad) for courier delivery.

## Inputs / Expected Context
- Current order attributes (birthday, member, first_order, gift_wrap, courier)
- Available shelf items and their requirements

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]
2. Pack item `e` (Decorative ribbon) always.
3. Do not pack `f`, `c`, `d`, `x`, or `y` unless explicitly required by other attributes (e.g., member status or courier delivery).
4. Seal the box only when it contains exactly one unit of `a`, `b`, and `e` and no other items.

## Verification
Check that the box contains exactly one unit of `a`, `b`, and `e` with no extras. Ensure no unnecessary items (f, c, d, x, y) are included.

## Constraints / Guardrails
- Only applicable when courier delivery is true.
- Does not handle other conditions like birthday or first_order directly.
- Must not include items not explicitly required by the policy.

## Output
A sealed box containing one unit each of a (Tea), b (Cookies), and e (Decorative ribbon), with no additional items.
