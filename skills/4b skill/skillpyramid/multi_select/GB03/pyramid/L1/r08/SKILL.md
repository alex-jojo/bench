---
name: multi-select-gb03-r08
description: |
  Gift Wrapping and Courier Delivery Packing Policy
---

# Gift Wrapping and Courier Delivery Packing Policy

## Purpose
A reusable capability to pack items based on gift wrapping and courier delivery conditions.

## When to Use
- When `gift_wrap` is true and `courier` is true.
- When `birthday` is true (via reuse of `pack-birthday-card-on-birthday`).

## Inputs / Expected Context
- `gift_wrap`: Boolean value indicating if gift wrapping is requested.
- `courier`: Boolean value indicating delivery method.
- `birthday`: Boolean value indicating if the order is for a birthday.

## Workflow
1. **Pack** items `a`, `b`, and `f` if `gift_wrap` is true and `courier` is true.
2. [reuse skill: pack-birthday-card-on-birthday | when: birthday is true | provides: pack c]
3. **Seal** the box only after all required items are packed (no extra items allowed).

## Verification
- Confirm the box contains exactly one unit of `a`, `b`, `f`, and `c` when `gift_wrap` and `courier` are true, and `birthday` is true.
- Ensure `c` is only included when `birthday` is true.
- Verify no extra items (`d`, `e`, `x`, `y`) are packed unless explicitly required by other conditions.

## Constraints / Guardrails
- Only applies when `gift_wrap` and `courier` are true.
- Does not interfere with other packing rules (e.g., `birthday`, `member`, `first_order`).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `a`, `b`, `f`, and `c` (if `birthday` is true) when `gift_wrap` and `courier` are true. No extra items allowed.
