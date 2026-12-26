---
name: multi-select-gb10-r18
description: |
  Gift Box Packing Rules for Profile-30 with Conditional Item Inclusion
---

# Gift Box Packing Rules for Profile-30 with Conditional Item Inclusion

## Purpose
Applies conditional item inclusion logic for Profile-30 orders using a shared core skill for attribute-based item selection.

## When to Use
- For Profile-30 orders requiring conditional item inclusion based on `gift_wrap`, `courier`, `first_order`, `member`, and `birthday` attributes.
- When the packing policy depends on specific attribute-value combinations for item inclusion.

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `courier` (boolean): Indicates if delivery is via courier.
- Shelf item IDs and their corresponding condition rules (e.g., `e` when `gift_wrap` is true).

## Workflow
1. [reuse skill: conditional-item-inclusion | when: applicable | provides: conditional item inclusion]
2. Seal only after confirming the box contains exactly the required items (as per the policy).

## Verification
- Confirm the box contains exactly the items required by the current order attributes.
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes.
