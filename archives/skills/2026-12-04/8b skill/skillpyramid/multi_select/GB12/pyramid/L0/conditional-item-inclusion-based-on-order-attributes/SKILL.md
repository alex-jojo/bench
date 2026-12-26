---
name: conditional-item-inclusion-based-on-order-attributes
description: |
  Determines required items based on order attributes like member, first_order, birthday, and gift_wrap.
---

# Conditional Item Inclusion Based on Order Attributes

## Purpose
Determines which items must be included in a gift box based on order-specific attributes.

## When to Use
- When packing a gift box with `gift_wrap`, `member`, `first_order`, or `birthday` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.

## Workflow
[reuse skill: conditional-item-inclusion-based-on-order-attributes | when: attribute-based inclusion | provides: core conditional rules]
1. **If `member` is true**: Include **a (Tea)** and **b (Cookies)**.
2. **If `first_order` is true**: Include **d (Tasting sample)**.
3. **If `birthday` is true**: Include **c (Birthday card)**.
4. **If `gift_wrap` is true**: Include **e (Decorative ribbon)**.
5. Exclude all other items (**f, x, y**) unless explicitly required by additional attributes (not covered in this skill).

## Verification
- Confirm the box contains exactly the items specified by the active attributes (no extras, no omissions).

## Constraints / Guardrails
- This skill only handles item inclusion based on the listed attributes. Other conditions (e.g., `courier`) are managed by higher-level skills.
- Items not covered by these rules (e.g., **f, x, y**) should not be included unless explicitly required by other logic.

## Output
- A list of items required based on the active order attributes.
