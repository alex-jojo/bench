---
name: multi-select-gb01-r08
description: |
  Provisional Skill for Gift Box Packing with Conditional Item Inclusion
---

# Provisional Skill for Gift Box Packing with Conditional Item Inclusion

## Purpose
Pack a gift box using observed inclusion patterns for items `a` ("Tea") and `b` ("Cookies"), delegating conditional logic for items `c`, `e`, and `f` to the [reuse skill: conditional-item-inclusion].

## When to Use
This skill applies when packing a gift box for an order with known attributes (`birthday`, `gift_wrap`, `courier`) and observed inclusion patterns for items `a` and `b`.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`, `member`, `first_order` (boolean values)
- Shelf inventory for items `a`, `b`, `c`, `e`, `f`, `d`, `x`, `y`
- Observed pattern: Items `a` and `b` are included in this case without confirmed conditions

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: item inclusion based on `birthday`, `gift_wrap`, `courier`]
2. Pack **items `a` ("Tea") and `b` ("Cookies")** based on observed patterns (no explicit rule confirmed).
3. Exclude **items `d`, `x`, `y`** unless new evidence indicates their inclusion.
4. Seal the box **only when** all required items are included and no unneeded items are present.

## Verification
- Confirm that items `c`, `e`, and `f` are included via the [reuse skill: conditional-item-inclusion] based on order attributes.
- Confirm that `a` and `b` are included per observed patterns (no explicit rule).
- Ensure no extraneous items (`d`, `x`, `y`) are added unless new conditions are validated.

## Constraints / Guardrails
- Items `a` and `b` are included based on observed patterns but lack confirmed conditions.
- Items `d`, `x`, `y` are excluded unless new evidence requires their inclusion.
- Does not override the atomic conditional logic for `c`, `e`, `f`.

## Output
A gift box containing items `a`, `b`, `c`, and `f` (as per R08's successful example) with conditional items managed via the [reuse skill: conditional-item-inclusion].
