---
name: gift-box-packing-policy-based-on-order-attributes
description: |
  Abstract skill defining the procedural schema for conditional item selection based on order attributes
---

# Gift Box Packing Policy Based on Order Attributes

## Purpose
Provides a standardized framework for evaluating order attributes, selecting items based on conditional rules, and sealing boxes according to store policy.

## When to Use
When packing a gift box for an order with attributes like `courier`, `birthday`, `first_order`, `gift_wrap`, or `member`. This skill abstracts the core decision-making process across all item-specific rules.

## Inputs / Expected Context
- Order attributes: `courier`, `birthday`, `first_order`, `gift_wrap`, `member`
- Shelf items: `a` (Tea), `b` (Cookies), `c` (Birthday card), `d` (Tasting sample), `e` (Decorative ribbon), `f` (Extra cushioning pad), `x` (Brand sticker), `y` (Coaster)
- Packing constraints: Items may depend on up to two attributes

## Workflow
1. **Attribute Evaluation**: Check the values of `courier`, `birthday`, `first_order`, `gift_wrap`, and `member` to determine applicable rules.
2. **Conditional Item Selection**: 
   - For each item, apply rules that specify when it is required (e.g., `pack(a)` if `first_order` is true).
   - Ensure no item is packed unless explicitly required by one or two attributes.
3. **Box Composition**: 
   - Add exactly one unit of each required item.
   - Avoid including unneeded items or extra units.
4. **Sealing**: 
   - Call `seal()` only after confirming the box contains all required items and no extras.
   - Validate that the final box matches the expected item counts based on attribute values.

## Verification
- Confirm the box contains exactly the required items (no omissions or extras).
- Ensure all packed items are explicitly tied to their triggering attributes.
- Validate that the sealing step occurs only after proper item selection.

## Constraints / Guardrails
- **Attribute Limits**: Items may depend on up to two attributes (e.g., `gift_wrap` and `birthday`).
- **No Extraneous Items**: Unneeded items or extra units invalidate task success.
- **Rule Specificity**: Lower-level skills define exact item-attribute mappings; this skill abstracts the procedural logic.

## Output
A sealed box containing exactly one unit of every item required by the order's attributes, with no unneeded items included.
