---
name: conditional-item-inclusion
description: |
  Conditionally include items based on order attributes like gift_wrap, birthday, first_order, and member.
---

# Conditional Item Inclusion

## Purpose
Determine which items to pack based on order attributes such as gift_wrap, birthday, first_order, and member.

## When to Use
- When packing a gift box and the order attributes are known.
- When the policy requires items to be included conditionally based on specific attributes.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `birthday` (boolean): Indicates if the order is for a birthday.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.
- `courier` (boolean): Indicates if the order is for courier delivery.

## Workflow
[reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, member | provides: conditional item inclusion rules]
1. **Check `gift_wrap`**: If true, pack `e` (Decorative ribbon).
2. **Check `birthday`**: If true, pack `c` (Birthday card).
3. **Check `first_order` or `member`**: If true, pack `a` (Tea) and `b` (Cookies).
4. **Avoid packing** items not explicitly required by the above conditions.
5. **Seal** the box only when it contains exactly the required items (no extras).

## Verification
- Confirm that the box contains exactly the items specified by the active attributes.
- Ensure no unneeded items are included (e.g., `x`, `y`, `f` unless explicitly required).

## Constraints / Guardrails
- Only includes items with confirmed conditions (e.g., `e` for `gift_wrap`, `c` for `birthday`).
- Excludes items with unresolved or varying conditions (e.g., `f`, `x`, `y`).
- Does not handle items dependent on untested attributes (e.g., `courier` for `f`).

## Output
- A sealed box containing exactly the items required by the active order attributes.
