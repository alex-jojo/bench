---
name: multi-select-gb10-r09
description: |
  Skill: Gift Box Packing Rules with Conditional Item Inclusion
---

# Gift Box Packing Rules with Conditional Item Inclusion

## Purpose
Applies conditional item inclusion rules to pack a gift box based on order attributes, using the core conditional-item-inclusion logic for evaluation.

## When to Use
- When packing a gift box with specific conditional requirements for items like Tea, Cookies, and Birthday card.
- When the packing policy depends on attributes like `birthday` and `gift_wrap`.

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- Shelf item IDs and their corresponding condition rules (e.g., `a` always required, `b` when `birthday` is true).

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item inclusion]
2. For each item in the output list from step 1, call `pack(item)` to add it to the box.
3. Call `seal()` only when the box contains exactly the items required by the current order attributes.

## Verification
- Confirm the box contains exactly the items required by the current order attributes.
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes.
