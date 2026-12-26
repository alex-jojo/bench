---
name: multi-select-gb12-r07
description: |
  Skill: Gift Box Packing for Profile-04 with Birthday Card Check
---

# Gift Box Packing for Profile-04 with Birthday Card Check

## Purpose
Pack items `a`, `b`, and `d` when `first_order` is true, while delegating the conditional inclusion of item `c` (Birthday card) to a shared skill.

## When to Use
When processing an order for Profile-04 where `first_order` is true, and the `birthday` attribute may require item `c`.

## Inputs / Expected Context
- Order slip with `first_order` and `birthday` attributes.
- Shelf items `a` (Tea), `b` (Cookies), `d` (Tasting sample), and `c` (Birthday card).

## Workflow
1. Pack one unit each of `a`, `b`, and `d` if `first_order` is true.
2. [reuse skill: check-birthday-include-c | when: `birthday` is true | provides: include item `c` in box]
3. Seal the box only after confirming no extra items (e.g., `x`) are included.

## Verification
- Confirm items `a`, `b`, and `d` are present if `first_order` is true.
- Verify item `c` is included **only when** `birthday` is true (delegated to `check-birthday-include-c`).
- Ensure no unneeded items (e.g., `x`) are present.

## Constraints / Guardrails
- This skill applies **only** to Profile-04's item requirements.
- Does not handle other items or attributes (e.g., `gift_wrap`, `courier`).
- Must not be used in isolation to determine full packing rules.

## Output
- A box containing `a`, `b`, and `d` if `first_order` is true, plus `c` if `birthday` is true.
- No changes to the box if `first_order` is false.
