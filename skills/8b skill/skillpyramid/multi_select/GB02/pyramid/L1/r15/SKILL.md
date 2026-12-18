---
name: multi-select-gb02-r15
description: |
  Skill: Gift Box Packing Rule for Non-Birthday, Member, Non-First Order, No Gift Wrap, No Courier
---

# Gift Box Packing Rule for Non-Birthday, Member, Non-First Order, No Gift Wrap, No Courier

## Purpose
Apply conditional item inclusion logic for gift box packing based on order attributes like member status and courier delivery.

## When to Use
- When packing a gift box for a non-birthday order.
- When the customer is a member but not a first-time buyer.
- When gift wrapping is not requested and courier delivery is not selected.

## Inputs / Expected Context
- `member` (boolean): Customer membership status.
- `first_order` (boolean): Whether the customer is placing their first order.
- `courier` (boolean): Delivery method (courier or pickup).
- `gift_wrap` (boolean): Gift wrapping request (always false for this profile).
- `birthday` (boolean): Birthday occasion (always false for this profile).

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, member | provides: conditional item inclusion]
2. Confirm that only items required by the active attributes are included.
3. Seal the box only after verifying no unneeded items (e.g., `x`, `y`, `c`, `d`) are present.

## Verification
- Ensure the box contains exactly the items specified by the active attributes.
- Validate that no extras (e.g., `x`, `y`, `c`, `d`) were included, as they did not earn rewards in the trajectory.

## Constraints / Guardrails
- Relies solely on the shared conditional logic for item inclusion.
- Excludes items like `x` (Brand sticker) and `y` (Coaster) unless explicitly required by the shared skill.
- Does not handle courier-specific items like `f` (Extra cushioning pad).

## Output
- A sealed box containing only the items required by the active order attributes (e.g., `a` for `member`-true, `b` for `first_order`-false).
