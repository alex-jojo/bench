---
name: multi-select-gb01-r14
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes while delegating conditional item inclusion to a shared atomic skill and handling unresolved uncertainty about `a` (Tea).

## When to Use
This skill is used during gift box packing when order attributes (`birthday`, `gift_wrap`, `courier`) may require specific items, and there is uncertainty about the inclusion of `a` (Tea).

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory for items `a`, `c`, `e`, `f`
- Access to the shared `conditional-item-inclusion` skill

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: conditional item inclusion]
2. Avoid packing `a` (Tea) unless confirmed by additional evidence (currently uncertain).
3. Seal the box only when exactly one unit of each required item (from step 1) is present and no extras.

## Verification
- Confirm that `c` is present if `birthday` is true.
- Confirm that `e` is present if `gift_wrap` is true.
- Confirm that `f` is present if `courier` is true.
- Ensure no extra copies of `c`, `e`, or `f` are added.
- Ensure `a` is not packed due to unresolved uncertainty.

## Constraints / Guardrails
- Does not include `a` (Tea) unless explicitly confirmed by new evidence.
- Relies on the `conditional-item-inclusion` skill for handling `c`, `e`, and `f`.
- Does not override other packing rules unrelated to the three conditions.

## Output
A gift box containing exactly one unit of each item (`c`, `e`, or `f`) whose corresponding attribute is true, with no extraneous items and no inclusion of `a` (Tea) due to uncertainty.
