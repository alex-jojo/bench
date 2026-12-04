---
name: multi-select-gb12-r06
description: |
  Provisional Gift-Packing Skill for Profile-25
---

# Provisional Gift-Packing Skill for Profile-25

## Purpose
Pack items for a gift box based on specific attribute conditions for Profile-25, including conditional inclusion of the Birthday card.

## When to Use
When processing an order for Profile-25 that may require conditional item inclusion based on attributes like `birthday` or `courier`.

## Inputs / Expected Context
- Order slip with attributes `birthday`, `courier`, and others.
- Shelf items `a` (Tea), `b` (Cookies), `c` (Birthday card), `f` (Extra cushioning pad).
- Access to the `check-birthday-include-c` skill for conditional card inclusion.

## Workflow
1. [reuse skill: check-birthday-include-c | when: birthday is true | provides: adds item c if needed]
2. Pack **`f`** if `courier` is true.
3. Seal the box when all required items are included (no extra items).

## Verification
- Confirm item `c` is present only when `birthday` is true.
- Ensure item `f` is present only when `courier` is true.
- Validate the box contains only `["a", "b", "c", "f"]` in the observed successful case.

## Constraints / Guardrails
- This skill applies **only** to Profile-25 and its observed conditions.
- Does not handle untested items (`d`, `e`, `x`, `y`) or unconfirmed attributes (`gift_wrap`, `first_order`).
- Must not be generalized beyond the observed profile without additional data.

## Output
- A gift box containing `["a", "b", "c", "f"]` when `birthday=true` and `courier=true`.
- No changes to the box if `birthday=false` or `courier=false`.
