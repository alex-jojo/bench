---
name: gift-box-packing-rules
description: |
  Canonical gift box packing rules based on order attributes, merging consistent item inclusion conditions across all observed profiles.
---

# Gift Box Packing Rules

## Purpose
Determines which items to include in a gift box based on order attributes like `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`.

## When to Use
- When packing a gift box for an order with specified attributes.
- When verifying item inclusion against observed order conditions.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`.
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`.

## Workflow
1. **Birthday card (c)**: Required if `birthday` is true.
2. **Decorative ribbon (e)**: Required if `gift_wrap` is true.
3. **Tasting sample (d)**: Required if `first_order` is true **or** `member` is true.
4. **Cookies (b)**: Required if `first_order` is true **or** `gift_wrap` is true.
5. **Tea (a)**: Required if `first_order` is true, `gift_wrap` is true, **or** `member` is true.
6. **Extra cushioning pad (f)**: Required if `courier` is true.
7. **Brand sticker (x)**: Required if `member` is true.
8. **Coaster (y)**: Uncertain; included in some gift-wrap scenarios but not universally confirmed.

9. Seal the box **only after** including all required items and **no extras**.

## Verification
- Confirm the box contains exactly one unit of each required item.
- Ensure no unneeded items (e.g., `y`) are included unless explicitly required by attribute combinations.

## Constraints / Guardrails
- **Unresolved conditions**: `y` (coaster) may depend on untested attributes.
- **Item overlap**: Some items (e.g., `a`, `b`) may be required by multiple attributes.
- **No defaults**: Items are required only if explicitly tied to attributes in this policy.

## Output
- A sealed box containing exactly the required items based on the order's attributes.
