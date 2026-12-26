---
name: multi-select-gb10-r04
description: |
  Gift Box Packing Rules with Conditional Item Inclusion
---

# Gift Box Packing Rules with Conditional Item Inclusion

## Purpose
Determines gift box contents based on order attributes using conditional item inclusion logic.

## When to Use
- When packing a gift box with conditional item requirements based on order attributes.
- When the packing policy depends on attributes like `gift_wrap`, `first_order`, and `member`.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- Shelf item IDs and their corresponding condition rules (e.g., `b` when `gift_wrap` is true).

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating conditional item requirements | provides: attribute-based item selection]
2. **Pack items based on the conditional-item-inclusion results**.
3. Seal the box only after confirming all required items are included (no extras, no missing items).

## Verification
- Confirm the box contains exactly the items required by the current order attributes.
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes.
