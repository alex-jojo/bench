---
name: multi-select-gb11-r12
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

# Gift Box Packing Rules Based on Order Attributes

## Purpose
Apply conditional item inclusion rules to pack items based on order attributes like first_order, courier, and gift_wrap.

## When to Use
- When packing a gift box with conditional requirements tied to order attributes
- When items need to be included/excluded based on boolean attributes

## Inputs / Expected Context
- Order attributes: `first_order`, `courier`, `birthday`, `gift_wrap`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), f (Extra cushioning pad)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack d]
4. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]
5. Pack **c (Birthday card)** only if `birthday` is true **and** `gift_wrap` is true.
6. Seal the box only after confirming all required items are included.

## Verification
- Confirm **a**, **b**, **d**, and **f** are packed when `first_order` and `courier` are true.
- Ensure **c** is included only when both `birthday` and `gift_wrap` are true.
- Validate no extra items are added to the box.

## Constraints / Guardrails
- Requires explicit attribute-value pairs for conditional logic
- Does not handle items with complex attribute dependencies
- Must be used with complementary rules for full packing logic

## Output
- A gift box containing exactly the required items based on order attributes
- Sealed box with no extra or missing items
