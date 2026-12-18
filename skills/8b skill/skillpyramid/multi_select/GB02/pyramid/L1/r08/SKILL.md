---
name: multi-select-gb02-r08
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Determine which items to pack based on order attributes like gift_wrap, birthday, and membership status, while reusing conditional inclusion logic from a shared skill.

## When to Use
- When packing a gift box and the order attributes are known.
- When the policy requires items to be included conditionally based on specific attributes.

## Inputs / Expected Context
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `birthday` (boolean): Indicates if the order is for a birthday.
- `first_order` (boolean): Indicates if the customer is placing their first order.
- `member` (boolean): Indicates if the customer is a store member.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion logic]  
2. **Confirm inclusion of item c (Birthday card)** if `birthday` is true.  
3. **Ensure items a (Tea) and b (Cookies)** are included based on the shared skill's logic (e.g., `first_order` or `member` status).  
4. **Exclude items d, e, f, x, y** unless explicitly required by the shared skill's conditions.  
5. **Seal** the box only when it contains exactly the required items (no extras).

## Verification
- Confirm that the box contains exactly the items specified by the active attributes.  
- Ensure no unneeded items are included (e.g., `d`, `e`, `f`, `x`, `y` unless explicitly required).  

## Constraints / Guardrails
- Only includes items with confirmed conditions (e.g., `c` for `birthday`).  
- Excludes items with unresolved or varying conditions (e.g., `d`, `f`, `x`, `y`).  
- Relies on the shared skill to handle conditional logic for `a`, `b`, and other items.  

## Output
- A sealed box containing exactly the items required by the active order attributes.
