---
name: attribute-driven-item-inclusion
description: |
  Unified framework for selecting gift box items based on order attributes using conditional logic, delegating specific attribute-based rules to multi-select-gb03-r01
---

# Attribute-Driven Item Inclusion

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill delegates specific attribute-based rules to multi-select-gb03-r01 while maintaining the core framework.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes (birthday, gift_wrap, courier, member, first_order) influence item inclusion
- When items must be included based on up to two attributes per item

## Inputs / Expected Context
- Order attributes: birthday (bool), gift_wrap (bool), courier (bool), member (bool), first_order (bool)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)
- Task success criteria: exact item quantities with no unneeded items

## Workflow
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components.
2. [reuse skill: multi-select-gb03-r01 | when: conditional item requirements | provides: attribute-specific inclusion rules]
3. **Validation**:
   - Ensure no unneeded items are packed (e.g., d when gift_wrap is true)
   - Confirm exact quantities for all required items
4. **Sealing**: Finalize the box only when it contains precisely the required items with no extras.

## Verification
- Check that all required items are included with correct quantities
- Confirm absence of unneeded items
- Validate that item inclusion aligns with attribute conditions

## Constraints / Guardrails
- Each item is determined by up to two attributes (e.g., first_order and gift_wrap)
- Core items (a, b) are always required
- Conditional items must be explicitly tied to attribute combinations
- No item can be removed once packed

## Output
- Sealed box containing exactly the required items based on attribute conditions
- No unneeded items included
- Correct quantity of each required item
