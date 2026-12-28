---
name: gift-packing-by-attributes
description: |
  When to use gift-packing-by-attributes.
---

# Gift Packing Based on Order Attributes

## Purpose
Provide a structured approach to determine which items to pack in a gift box based on order attributes like birthday, gift wrap, courier delivery, member status, and first-order status.

## When to Use
When the task involves packing a gift box according to the order's attributes, including but not limited to birthday occasions, gift wrapping preferences, delivery method, membership status, and first-order status.

## Inputs / Expected Context
- Order attributes: birthday (boolean), gift_wrap (boolean), courier (boolean), member (boolean), first_order (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: multi-select-gb10-r20 | when: first_order: true and gift_wrap: false | provides: pack a, b, f and handle unresolved items as per r20's rules]
2. Pack items according to the determined conditions, ensuring each required item is included exactly once.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Verification
- Confirm that the final sealed box contains exactly the required items (one unit each) as determined by the order attributes.
- Ensure no extra items are included beyond those required by the attributes.

## Constraints / Guardrails
- Items may be required based on combinations of up to two attributes (e.g., `gift_wrap` and `courier`).
- The sealed box must contain exactly the required items, with no extras or missing items.
- Unresolved uncertainties (e.g., `x` or `y`) are handled by lower-level skills or further evidence.

## Output
A sealed gift box containing exactly the required items based on the order attributes, with no extra or missing items.
