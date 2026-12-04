---
name: multi-select-gb12-r19
description: |
  Gift-Packing Skill for Profile-02 with birthday card delegation
---

# Gift-Packing Skill for Profile-02

## Purpose
Pack items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when `member: true` and `first_order: false`, with conditional inclusion of `c` (Birthday card) via delegated birthday check.

## When to Use
When `member: true` and `first_order: false`, and the order may require a Birthday card based on the `birthday` attribute.

## Inputs / Expected Context
- Order slip with `member`, `first_order`, and `birthday` attributes.
- Shelf items `a`, `b`, `d`, and `c` available for packing.

## Workflow
1. Pack `a`, `b`, and `d` when `member: true` and `first_order: false`.
2. [reuse skill: check-birthday-include-c | when: birthday attribute is true | provides: conditional inclusion of item `c`]
3. Seal the box after adding one unit of each required item.

## Verification
- Confirm item `c` is present in the box **only when** `birthday: true` (via delegated check).
- Ensure items `a`, `b`, and `d` are packed under `member: true` and `first_order: false`.

## Constraints / Guardrails
- This skill applies **only** to the `member`, `first_order`, and `birthday` attributes.
- Does not handle other items or attributes (e.g., `gift_wrap`, `courier`).
- Must not be used in isolation to determine full packing rules.

## Output
- A single unit of items `a`, `b`, and `d` when `member: true` and `first_order: false`.
- A single unit of item `c` (Birthday card) if `birthday: true` (delegated via reuse).
