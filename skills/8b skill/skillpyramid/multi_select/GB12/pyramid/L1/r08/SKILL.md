---
name: multi-select-gb12-r08
description: |
  Gift Box Packing Rules for Profile-22 with Conditional Item Inclusion
---

# Gift Box Packing Rules for Profile-22 with Conditional Item Inclusion

## Purpose
Determines required items for gift boxes based on order attributes and profile-specific rules.

## When to Use
- When packing a gift box for Profile-22 with `member`, `first_order`, `birthday`, `gift_wrap`, or `courier` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is required.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: member, first_order, birthday, gift_wrap are true | provides: a, b, c, e]
2. Pack `d` (Tasting sample) if `courier` is true.  
3. Pack `f` (Extra cushioning pad) if `first_order` is true.  
4. Seal the box only after confirming all required items are included and no extras are present.  

## Verification
- Confirm the box contains exactly the items specified by the active attributes (no extras, no omissions).

## Constraints / Guardrails
- This skill applies specifically to Profile-22. Adjustments may be needed for other profiles.
- Items not covered by these rules (e.g., **f, x, y**) should not be included unless explicitly required by other logic.

## Output
- A list of items required based on the active order attributes and profile-specific rules.
