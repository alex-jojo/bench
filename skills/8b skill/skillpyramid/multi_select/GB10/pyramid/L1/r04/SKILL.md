---
name: multi-select-gb10-r04
description: |
  Skill: Gift Box Packing Policy for `gift_wrap = true` with reuse of atomic operation
---

# Skill: Gift Box Packing Policy for `gift_wrap = true`  
## Purpose
Apply gift wrapping policy by reusing atomic operation for packing essential items when `gift_wrap` is true.

## When to Use
- When `gift_wrap` is true and the box is being prepared for sealing.

## Inputs / Expected Context
- `gift_wrap` attribute must be true.
- The box is empty or contains only required items.

## Workflow
1. [reuse skill: pack-a-b-f-for-gift-wrap | when: gift_wrap is true | provides: pack a, b, f]
2. Seal the box.

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, and `f` when `gift_wrap` is true.
- Ensure no other items are present unless explicitly required by other attributes (e.g., `birthday`, `courier`).

## Constraints / Guardrails
- This operation is **only** valid when `gift_wrap` is true.
- Other items (e.g., `c`, `e`, `x`, `y`, `d`) are handled by separate rules and should not be included here.
- This skill does **not** account for exceptions or additional conditions (e.g., `first_order`, `member`).

## Output
- A sealed box containing exactly `a`, `b`, and `f` when `gift_wrap` is true.
