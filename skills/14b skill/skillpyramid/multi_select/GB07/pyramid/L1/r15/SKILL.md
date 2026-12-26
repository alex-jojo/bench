---
name: multi-select-gb07-r15
description: |
  Provisional Skill for Gift Box Packing with Conditional Reuse
---

# Provisional Skill for Gift Box Packing with Conditional Reuse

## Purpose
Pack gift box items with conditional logic for birthday cards, gift wrapping, and courier delivery, delegating core conditions to a shared atomic skill.

## When to Use
When handling gift box packing tasks with order attributes like birthday, gift_wrap, or courier.

## Inputs / Expected Context
Order slip with attributes: birthday (bool), gift_wrap (bool), courier (bool)

## Workflow
1. [reuse skill: conditional-item-pack | when: birthday, gift_wrap, or courier attributes are true | provides: item c, e, or f packing based on conditions]
2. Avoid packing **`x`** (Brand sticker) as it is explicitly unneeded.
3. Do not assume other items (e.g., `a`, `b`, `d`, `y`) are required based on `first_order`, `member`, or other untested attributes.

## Verification
- Item `c` is present only when `birthday` is true.
- Item `e` is present only when `gift_wrap` is true.
- Item `x` is never packed.
- No unneeded items (e.g., `a`, `b`, `d`, `y`) are included.

## Constraints / Guardrails
- Do not pack items `a`, `b`, `d`, `x`, `y`, or extra copies of `c`, `e`, `f`.
- Only one unit of each required item is allowed.
- Avoid making assumptions about item inclusion based on untested attributes like `member` or `first_order`.

## Output
A box containing exactly one unit of item `c` (if `birthday` is true), item `e` (if `gift_wrap` is true), and item `f` (if `courier` is true), with no unneeded items.
