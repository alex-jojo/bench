---
name: conditional-item-inclusion-based-on-attributes
description: |
  Evaluates item inclusion in gift boxes using order attributes with conditional logic
---

# Conditional Item Inclusion Based on Attributes

## Purpose
Determines whether an item should be included in a gift box based on order attributes like birthday, member status, first_order, courier delivery, and gift wrapping.

## When to Use
- When evaluating conditional inclusion rules for items a, b, c, d, e, f, y
- When determining required items for a gift box

## Inputs / Expected Context
- Order attributes: birthday (bool), member (bool), first_order (bool), courier (bool), gift_wrap (bool)
- Item ID (string) to evaluate for inclusion

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: evaluating inclusion conditions | provides: core conditional evaluation logic]
2. **Check item-specific conditions** against order attributes:
   - **Item 'c' (Birthday card)**: Include if `birthday` is true
   - **Item 'f' (Extra cushioning pad)**: Include if `courier` is true
   - **Items 'a' (Tea) and 'b' (Cookies)**: Include if `first_order` or `member` is true
   - **Item 'd' (Tasting sample)**: Include if `gift_wrap` is true
   - **Item 'e' (Decorative ribbon)**: Include if `gift_wrap` is true
   - **Item 'y' (Coaster)**: Include if `courier` is true
3. **Return true** if conditions are met, **false** otherwise

## Verification
- Confirm items are included exactly when their conditions are met
- Ensure no items are included when conditions are false

## Constraints / Guardrails
- Only applies to items a, b, c, d, e, f, y
- Conditions are mutually exclusive per item
- Does not handle packing or sealing operations

## Output
Boolean indicating whether the item should be included based on order attributes
