---
name: multi-select-gb10-r19
description: |
  Gift Box Packing Rules with Conditional Item Inclusion (revised)
---

# Gift Box Packing Rules with Conditional Item Inclusion (R19)

## Purpose
Applies conditional item inclusion logic to pack a gift box based on order attributes, with focus on unresolved item rules.

## When to Use
- When packing a gift box with conditional requirements for items a, b, d, e, x.
- When gift wrapping conditions (gift_wrap) and delivery type (courier) influence item inclusion.

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is via courier.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- Shelf item IDs (a, b, c, d, e, f, x, y) and their inclusion conditions.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, `courier`, `first_order`, and `member` are evaluated | provides: conditional item inclusion logic]
2. Pack all items returned by the shared skill's output list.
3. Use `seal()` only when the box contains exactly the required items (no extras).

## Verification
- Confirm the box contains all required items (including conditionally required items from shared logic).
- Ensure no unneeded items are included and all required items are present.

## Constraints / Guardrails
- Only valid shelf items (a, b, c, d, e, f, x, y) can be packed.
- Items cannot be removed once packed.
- Sealing is only allowed when the box contains the correct items.

## Output
- A sealed box with exactly the items required by the order attributes, including conditionally required items from shared logic.
