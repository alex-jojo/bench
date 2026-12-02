---
name: multi-select-gb12-r19
description: |
  Gift box packing rules with conditional item inclusion and courier-specific adjustments
---

# Gift Box Packing Rules with Conditional Item Inclusion

## Purpose
Packs a gift box by applying core conditional item rules and adding courier-specific adjustments.

## When to Use
- When packing a gift box with `member`, `first_order`, `birthday`, or `gift_wrap` attributes set to true, and `courier` delivery is requested.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.
- `courier` (boolean): Indicates if delivery is via courier.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: `member`, `first_order`, `birthday`, or `gift_wrap` is true | provides: core item-attribute mappings]
2. **If `courier` is true**: Include **f (Extra cushioning pad)**.
3. **Avoid** packing `c`, `e`, `f`, `x`, or `y` unless their conditions are confirmed.
4. **Seal** the box only after confirming all required items are included and no extras are present.

## Verification
- Confirm the box contains exactly the items from the conditional skill plus any courier-specific additions (e.g., `f`).
- Ensure no unaccounted items are present.

## Constraints / Guardrails
- Relies on `conditional-item-inclusion-based-on-order-attributes` for core rules.
- Courier adjustments (`f`) are additive, not replacement.
- Items not covered by core rules (`c`, `e`, `x`, `y`) require explicit conditions.

## Output
- A sealed box containing core conditionally required items and courier-specific additions.
