---
name: gift-packing-attribute-mapping
description: |
  High-level framework for attribute-driven gift packing, abstracting common logic across profile-specific rules
---

## Purpose
Provides a generalized workflow for mapping customer order attributes to item inclusion, enabling dynamic packing decisions based on attribute combinations.

## When to Use
When a gift needs to be packed according to customer order attributes (first_order, birthday, courier, gift_wrap, member) and specific item inclusion rules.

## Inputs / Expected Context
- Order attributes: first_order, birthday, courier, gift_wrap, member
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. **Attribute Evaluation**: Analyze the values of order attributes (first_order, birthday, courier, gift_wrap, member).
2. **Item Inclusion Mapping**: Apply attribute-specific rules to determine which items to pack:
   - a (Tea): Required by first_order or member
   - b (Cookies): Required by first_order
   - c (Birthday card): Required by birthday
   - d (Tasting sample): Required by courier
   - e (Decorative ribbon): Required by gift_wrap
   - f (Extra cushioning pad): Required by courier
   - x (Brand sticker): Required by member
   - y (Coaster): Required by gift_wrap
3. **Conditional Combinations**: Apply profile-specific rules that combine attributes (e.g., first_order + gift_wrap, birthday + courier).
4. **Sealing**: Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
- Confirm the box contains exactly one unit of each required item based on attribute combinations.
- Ensure no extra items are included beyond those required by the attribute rules.

## Constraints / Guardrails
- The box must contain exactly one unit of each required item and no others.
- No item can be removed once packed.
- Sealing must occur only after verifying the box meets the criteria.
- Profile-specific rules may override general attribute mappings when applicable.

## Output
A sealed gift box containing exactly one unit of each item required by the customer's order attributes and profile-specific rules.
