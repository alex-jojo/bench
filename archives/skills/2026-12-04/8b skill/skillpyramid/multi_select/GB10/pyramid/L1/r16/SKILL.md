---
name: multi-select-gb10-r16
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Order Attributes  

## Purpose
Determines which items to pack based on order attributes using conditional logic from the shared skill.

## When to Use
- When packing a gift box with conditional item requirements based on order attributes.
- When the packing policy depends on attribute values like `birthday`, `gift_wrap`, `courier`, `first_order`, or `member`.

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is via courier.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- Shelf item IDs and their corresponding condition rules (e.g., `c` when `birthday` is true).

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item inclusion logic]
2. For each item in the output list from the shared skill, call `pack(item)`.
3. Seal the box **only** when it contains exactly the required items (no extras, no omissions).

## Verification
- Confirm the box contains exactly the items required by the current order attributes.
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes.
