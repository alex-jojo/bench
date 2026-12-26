---
name: conditional-item-inclusion
description: |
  Determines required items for gift boxes based on order attributes using conditional logic
---

# Conditional Item Inclusion Skill

## Purpose
Selects items for inclusion in a gift box based on order attributes like `birthday`, `gift_wrap`, `member`, `first_order`, and `courier`.

## When to Use
When evaluating order attributes to determine which items must be included in the gift box.

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `courier` (boolean): Indicates if delivery is via courier.

## Workflow
[reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: attribute-based item selection]

1. **Check `birthday`**: Include `c` (Birthday card) if true.
2. **Check `gift_wrap`**: Include `a` (Tea), `b` (Cookies), `e` (Ribbon), and `f` (Cushioning pad) if true.
3. **Check `member`**: Include `x` (Brand sticker) if true.
4. **Check `first_order`**: Include `b` (Cookies) and `d` (Tasting sample) if true.
5. **Check `courier`**: Include `f` (Cushioning pad) and `y` (Coaster) if true.
6. **Output**: Return the list of items matching all applicable conditions.

## Verification
Confirm the output list matches exactly the items required by the evaluated attributes, with no extras or omissions.

## Constraints / Guardrails
- Items are included only if their conditions are explicitly met.
- No item is added unless its inclusion rule is triggered by at least one attribute.
- Overlapping conditions (e.g., `gift_wrap` and `courier` both true) do not override individual item rules.

## Output
A list of item IDs (e.g., `["a", "c", "f"]`) representing the items required for the current order attributes.
