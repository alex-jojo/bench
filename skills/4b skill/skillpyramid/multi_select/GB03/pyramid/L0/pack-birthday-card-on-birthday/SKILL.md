---
name: pack-birthday-card-on-birthday
description: |
  Pack the birthday card (c) when the birthday attribute is true
---

# Pack Birthday Card on Birthday

## Purpose
A reusable capability to pack the birthday card when the birthday attribute is true.

## When to Use
- When the order has `birthday: true` and no other conflicting attributes.

## Inputs / Expected Context
- `birthday`: Boolean value indicating if the order is for a birthday.
- `gift_wrap`: Boolean value (optional, but relevant for other conditions).
- `member`: Boolean value (optional, but relevant for other conditions).

## Workflow
1. Check if `birthday` is true.
2. If true, [reuse skill: pack-birthday-card-on-birthday | when: birthday: true | provides: pack birthday card].
3. Do not pack `c` if `birthday` is false.

## Verification
- Confirm the box contains exactly one unit of `c` when `birthday` is true.
- Ensure `c` is not present when `birthday` is false.

## Constraints / Guardrails
- Only applies when `birthday` is true.
- Does not interfere with other packing rules (e.g., gift_wrap, member, first_order).
- Assumes no conflicting conditions override this rule.

## Output
A box containing exactly one unit of `c` (Birthday card) when `birthday` is true, and no `c` otherwise.
