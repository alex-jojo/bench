---
name: multi-select-gb12-r18
description: |
  Gift box packing rules with conditional item inclusion based on order attributes
---

# Gift Box Packing Rules with Conditional Inclusion

## Purpose
Packs a gift box according to order attributes using shared conditional logic for item inclusion.

## When to Use
- When packing a gift box with `gift_wrap`, `member`, `first_order`, or `birthday` attributes set to true.
- When `courier` delivery is required for extra cushioning.

## Inputs / Expected Context
- `member` (boolean): Customer membership status.
- `first_order` (boolean): First purchase indicator.
- `birthday` (boolean): Birthday occasion marker.
- `gift_wrap` (boolean): Gift wrapping request.
- `courier` (boolean): Courier delivery selection.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: attributes are defined | provides: core item inclusion logic]
2. If `courier` is true, pack **f (Extra cushioning pad)**.
3. Seal the box only after confirming all required items are included (no extras, no omissions).

## Verification
- Confirm the box contains items from the shared logic plus **f** if `courier` is true.
- Ensure no unneeded items (e.g., **c, e, x, y**) are included unless explicitly required.

## Constraints / Guardrails
- Relies on the shared skill for core item logic; handles `courier` condition separately.
- Items not covered by shared rules (**e, x, y**) should not be included unless explicitly required.

## Output
- A sealed box containing items from shared logic and **f** if `courier` is true.
