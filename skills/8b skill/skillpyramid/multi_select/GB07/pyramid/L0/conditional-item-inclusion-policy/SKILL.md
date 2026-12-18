---
name: conditional-item-inclusion-policy
description: |
  Abstract skill for conditional item inclusion based on order attributes
---

# Conditional Item Inclusion Policy Based on Order Attributes

## Purpose
Determine required items for a gift box by evaluating order attributes and applying conditional rules to include/exclude items.

## When to Use
- When packing a gift box with conditional item inclusion based on attributes like `birthday`, `member`, `gift_wrap`, `courier`, or `first_order`.

## Inputs / Expected Context
- Order attributes: `birthday`, `member`, `gift_wrap`, `courier`, `first_order`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)

## Workflow
1. **Evaluate Attributes**: Check the values of `birthday`, `member`, `gift_wrap`, `courier`, and `first_order`.
2. **Apply Conditional Rules**: 
   - Include `a` (Tea) if `member` or `first_order` is true.
   - Include `b` (Cookies) if `member` or `first_order` is true.
   - Include `c` (Birthday card) if `birthday` is true.
   - Include `d` (Tasting sample) if `courier` is true.
   - Always include `f` (Extra cushioning pad).
   - Include `e` (Decorative ribbon) if `gift_wrap` is true.
   - Exclude `y` (Coaster) unless explicitly required.
3. **Pack Items**: Use `pack(item)` for each required item based on the above rules.
4. **Seal Box**: Call `seal()` only when the box contains exactly the required items and no extras.

## Verification
- Confirm the box contains one unit of each required item and no unneeded items.
- Validate that all included items match the attribute-driven rules.

## Constraints / Guardrails
- Do not include items without explicit attribute-based rules.
- Always include `f` (Extra cushioning pad) regardless of attributes.
- Exclude `y` (Coaster) unless a specific rule mandates it.
- Avoid assumptions beyond the provided evidence; rules may vary across profiles.

## Output
A sealed box containing exactly the items required by the order attributes, with no extras or omissions.
