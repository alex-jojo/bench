---
name: multi-select-gb04-r18
description: |
  Gift Packing Skill (Profile-15) with reused birthday card logic
---

# Gift Packing Skill (Profile-15)

## Purpose
Pack a gift box according to observed conditions, delegating birthday card inclusion to a lower-level atomic skill.

## When to Use
This skill is triggered when processing gift box orders under profile-15, particularly when `birthday` is true or `gift_wrap` is true.

## Inputs / Expected Context
- Order attributes including `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`
- Access to the shelf inventory (items `c`, `e`, `a`, `b`, `d` must be available if included)

## Workflow
1. **Pack required items** based on observed conditions:
   - [reuse skill: include-birthday-card-when-birthday-true | when: birthday is true | provides: includes item c (Birthday card)]
   - Add `e` (Decorative ribbon) if `gift_wrap` is true.
   - Include `a` (Tea), `b` (Cookies), and `d` (Tasting sample) if their inclusion aligns with `first_order`, `member`, or `gift_wrap` (unconfirmed).
2. **Seal the box** once all required items are packed, ensuring no duplicates or extraneous items.

## Verification
- Confirm that the gift box contains exactly one unit of item `c` when `birthday` is true
- Confirm that the gift box contains no units of item `c` when `birthday` is false
- Confirm that item `e` is included if `gift_wrap` is true
- Confirm that the box contains no unneeded items (e.g., `f`, `x`, `y`) unless explicitly required

## Constraints / Guardrails
- Only applicable when `birthday` is explicitly true or false
- Does not handle other item inclusion rules beyond those explicitly documented
- Does not modify or check other order attributes beyond those referenced

## Output
- A gift box containing item `c` (Birthday card) if `birthday` is true
- A gift box without item `c` if `birthday` is false
- A gift box with item `e` (Decorative ribbon) if `gift_wrap` is true
- A gift box with items `a`, `b`, and/or `d` if their inclusion aligns with unconfirmed triggers
