---
name: multi-select-gb10-r13
description: |
  Gift Box Packing Rules with Conditional Item Inclusion and Courier Handling
---

# Gift Box Packing Rules with Conditional Item Inclusion and Courier Handling

## Purpose
Applies conditional item inclusion logic to pack gift boxes based on order attributes, with specific handling for courier-dependent items.

## When to Use
- When packing a gift box with conditional item requirements based on order attributes.
- When the packing policy includes profile-specific rules for courier-dependent items.

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is via courier.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- Shelf item IDs and their corresponding condition rules.

## Workflow
1. **Check order attributes**: Confirm `birthday`, `gift_wrap`, `first_order`, and `courier`.
2. **Delegate conditional inclusion**: [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, `first_order`, `courier` | provides: item inclusion based on order attributes]
3. **Handle untested cases**: If `courier` is true, include `f` (Extra cushioning pad) and `y` (Coaster) for untested scenarios.
4. **Seal the box** only after confirming the box contains exactly the required items (no extras, no omissions).

## Verification
- Confirm the box contains exactly the items required by the current order attributes.
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes, including courier-specific additions when applicable.
