---
name: multi-select-gb02-r16
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion via Reuse
---

# Gift Packing Skill (Provisional) with Conditional Item Inclusion via Reuse

## Purpose
Packs gift items based on order attributes by reusing conditional item inclusion logic.

## When to Use
- When packing a gift box with known order attributes.
- When conditional item inclusion logic is already defined in `conditional-item-inclusion`.

## Inputs / Expected Context
- `gift_wrap` (boolean): Gift wrapping request.
- `birthday` (boolean): Birthday occasion.
- `first_order` (boolean): First-time customer.
- `member` (boolean): Store membership status.
- `courier` (boolean): Courier delivery.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion]
2. Verify box contains exactly the items specified by active attributes.
3. Seal only when required items are present (no extras, no omissions).

## Verification
- Confirm box matches required items from `conditional-item-inclusion`.
- Ensure no unneeded items (e.g., `d`, `x`, `y`, `f`) are included.

## Constraints / Guardrails
- Relies on `conditional-item-inclusion` for core logic.
- Does not handle items dependent on untested attributes (e.g., `courier` for `f`).

## Output
- Sealed box with items required by active order attributes.
