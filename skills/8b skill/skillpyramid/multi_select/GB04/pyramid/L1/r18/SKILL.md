---
name: multi-select-gb04-r18
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Inclusion
---

# Gift Box Packing Rules Based on Order Attributes with Conditional Inclusion

## Purpose
Applies conditional item inclusion logic from a shared skill while handling attribute-specific exclusions and sealing procedures.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes (birthday, courier, first_order, member, gift_wrap) are known

## Inputs / Expected Context
- `birthday` (boolean): Indicates if the order is for a birthday
- `courier` (boolean): Indicates if delivery is via courier
- `first_order` (boolean): Indicates if this is the customer's first purchase
- `member` (boolean): Indicates if the customer is a store member
- `gift_wrap` (boolean): Indicates if gift wrapping is requested

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: birthday, gift_wrap, first_order, member, courier | provides: conditional item inclusion]
2. **Exclude items `f` (Extra cushioning pad), `x` (Brand sticker), and `y` (Coaster)** if not explicitly required by other conditions.
3. **Seal** the box only after confirming all required items are included and no unneeded items are present.

## Verification
- Confirm items are included exactly when their conditions are met
- Ensure no unneeded items are added

## Constraints / Guardrails
- Only handles attribute-specific exclusions and sealing procedures
- Must be combined with the shared conditional inclusion skill for full packing logic
- Does not manage unique item rules (e.g., d, e, x, y)

## Output
- Sealed gift box containing items required by order attributes
