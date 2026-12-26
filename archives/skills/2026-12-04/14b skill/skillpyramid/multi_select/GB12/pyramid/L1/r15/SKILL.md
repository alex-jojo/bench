---
name: multi-select-gb12-r15
description: |
  Gift-Packing Skill for Store Instance with Birthday Card Reuse
---

# Gift-Packing Skill for Store Instance

## Purpose
Pack a gift box based on observed attributes (`birthday`, `gift_wrap`) and reuse a verified atomic capability for birthday-specific item inclusion.

## When to Use
When processing an order with known `birthday` and `gift_wrap` attributes, and the shelf contains items `c` (Birthday card) and `f` (Extra cushioning pad).

## Inputs / Expected Context
- Order slip with `birthday` and `gift_wrap` attributes.
- Shelf items `c` (Birthday card) and `f` (Extra cushioning pad) available.
- No other item-specific constraints beyond `birthday` and `gift_wrap`.

## Workflow
1. **Pack required items**:
   [reuse skill: check-birthday-include-c | when: birthday: true | provides: add item c to box]
   - If `gift_wrap` is true, call `pack("f")` to add one unit of Extra cushioning pad.
2. **Seal the box** when all required items are added and no extraneous items are present.

## Verification
- Confirm item `c` is present **only when** `birthday: true`.
- Confirm item `f` is present **only when** `gift_wrap: true`.
- Ensure no other items are added without explicit attribute triggers.

## Constraints / Guardrails
- This skill assumes no other attributes (e.g., `member`, `first_order`, `courier`) influence item selection.
- Does not handle unresolved cases for items `a`, `b`, `d`, `e`, `x`, or `y`.
- Must not be used in isolation to determine full packing rules.

## Output
- A gift box containing:
  - Item `c` (Birthday card) if `birthday: true`.
  - Item `f` (Extra cushioning pad) if `gift_wrap: true`.
  - No other items.
