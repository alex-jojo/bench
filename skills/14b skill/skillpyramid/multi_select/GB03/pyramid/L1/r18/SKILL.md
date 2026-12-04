---
name: multi-select-gb03-r18
description: |
  Provisional Skill for Gift Box Packing (Instance: profile-22) with conditional item inclusion
---

# Provisional Skill for Gift Box Packing (Instance: profile-22)

## Purpose
Pack gift box with `a` (Tea), `b` (Cookies), and `d` (Tasting sample) for `first_order = true` and `courier = true`, while reusing conditional logic for `c` (Birthday card) and `e` (Ribbon).

## When to Use
Triggered when `first_order = true` and `courier = true`, with optional conditional inclusion of `c` and `e` based on order attributes.

## Inputs / Expected Context
- Order attributes: `first_order` (boolean), `courier` (boolean), `birthday` (boolean), `gift_wrap` (boolean).
- Shelf availability of items `a`, `b`, `d`, `c`, and `e`.

## Workflow
1. If `first_order = true` and `courier = true`, pack one unit each of `a` (Tea), `b` (Cookies), and `d` (Tasting sample).
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` | provides: conditional inclusion of `c` (Birthday card) and `e` (Decorative ribbon)]
3. Seal the box after all required items are added.

## Verification
- Confirm `a`, `b`, and `d` are present when `first_order = true` and `courier = true`.
- Confirm `c` is present when `birthday = true` and `e` is present when `gift_wrap = true`.
- Ensure no extraneous items are included beyond those conditionally required.

## Constraints / Guardrails
- Only applies to items `a`, `b`, `d`, `c`, and `e`.
- Assumes shelf availability of required items.
- Does not handle other attributes (`member`, `gift_wrap` for `a`/`b`).

## Output
Exactly one unit of `a`, `b`, and `d` (if `first_order = true` and `courier = true`), plus conditional inclusion of `c` (if `birthday = true`) and/or `e` (if `gift_wrap = true`).
