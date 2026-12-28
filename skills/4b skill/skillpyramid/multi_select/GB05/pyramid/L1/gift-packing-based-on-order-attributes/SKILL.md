---
name: gift-packing-based-on-order-attributes
description: |
  When to use gift-packing-based-on-order-attributes.
---

# Gift Packing Based on Order Attributes

## Applicability
- **Attribute-Driven Packing**: Used when order attributes (birthday, gift_wrap, member, first_order, courier) determine required items.

## Purpose
Provide a high-level pattern for packing gifts based on order attributes, abstracting the logic of conditional item inclusion.

## When to Use
- When order attributes (birthday, gift_wrap, member, first_order, courier) define required items.
- When packing must follow attribute-specific rules for item inclusion.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `member`, `first_order`, `courier`.
- Shelf items with conditional inclusion rules based on attributes.

## Workflow
1. **Evaluate Attributes**: Check each attribute's truth value (true/false).
2. **Pack Required Items**:
   - Include items based on attribute conditions (e.g., `gift_wrap` true → pack `e`).
   - Use attribute-specific rules from lower-level skills (e.g., `member` true → pack `x`).
3. **Seal Box**: Only after confirming the box contains exactly one unit of each required item and no extras.

## Verification
- Ensure the sealed box matches the required items derived from attributes.
- Confirm no extra items are included beyond those dictated by attributes.

## Constraints / Guardrails
- **Attribute-First Logic**: Packing decisions are strictly based on attribute values, not names.
- **Exact Matching**: The box must contain exactly one unit of each required item, no more or less.
- **No Overriding Rules**: Lower-level skills must delegate to this abstract skill without adding unobserved conditions.

## Output
A sealed box containing exactly the items required by the order attributes, with no extras.
