---
name: multi-select-gb12-r09
description: |
  Gift Packing Skill for Profile-16 with Delegated Birthday Check
---

# Gift Packing Skill for Profile-16 with Delegated Birthday Check

## Purpose
Handle courier-specific packing (items `f` and `y`) and delegate birthday card inclusion to a shared skill. Ensures only required items are packed based on `courier` and `birthday` attributes.

## When to Use
When processing orders for Profile-16 where `courier` delivery is requested, and optionally when `birthday` is true (handled via reuse).

## Inputs / Expected Context
- Order slip with `courier` and `birthday` attributes.
- Shelf items `f` (Extra cushioning pad), `y` (Coaster), and `c` (Birthday card) available.
- Access to the `check-birthday-include-c` skill for birthday logic.

## Workflow
1. If `courier` is true, pack one unit of `f` (Extra cushioning pad) and `y` (Coaster).
2. [reuse skill: check-birthday-include-c | when: birthday attribute is true | provides: conditional inclusion of item `c` (Birthday card)]
3. Avoid packing items `a`, `b`, `d`, `e`, `x` unless explicitly required by other attributes (untested in this profile).
4. Seal the box only when it contains exactly one unit of `f` and `y` (and `c` if `birthday` is true) and no other items.

## Verification
- Confirm `f` and `y` are present if `courier` is true.
- Ensure item `c` is included **only when** `birthday` is true (verified via the reused skill).
- Validate no extraneous items (e.g., `a`, `b`) are packed unless explicitly required.

## Constraints / Guardrails
- Does not handle attributes beyond `courier` and `birthday` (delegated).
- Assumes `check-birthday-include-c` correctly manages `birthday` logic.
- Avoids assuming roles of `first_order`, `member`, or `gift_wrap` in item selection.

## Output
- A sealed box containing `f` and `y` (and `c` if `birthday` is true) with no other items.
