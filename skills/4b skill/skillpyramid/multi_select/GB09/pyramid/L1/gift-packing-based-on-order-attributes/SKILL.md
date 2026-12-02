---
name: gift-packing-based-on-order-attributes
description: |
  High-level pattern for applying fixed packing policy using order attributes to determine required items
---

# Gift Packing Based on Order Attributes

## Purpose
A high-level abstraction of the fixed packing policy that uses order attributes (birthday, courier, gift_wrap, first_order, member) to determine required items for gift packing.

## When to Use
Whenever the store needs to pack a gift box based on the order's attributes, including but not limited to birthday occasions, courier delivery, gift wrapping, first-time purchases, and member status.

## Inputs / Expected Context
- Order attributes: birthday (boolean), courier (boolean), gift_wrap (boolean), first_order (boolean), member (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Evaluate each order attribute to determine required items:
   - Birthday: require c (Birthday card) if true
   - Courier: require f (Extra cushioning pad) if true
   - Gift wrap: require e (Decorative ribbon), x (Brand sticker), y (Coaster) if true
   - First order: require a (Tea), b (Cookies), d (Tasting sample) if true
   - Member: require a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker) if true
2. Pack items based on attribute combinations (each item required by at most two attributes)
3. Seal the box only when it contains exactly one unit of each required item and no others

## Verification
- Confirm the box contains exactly one unit of each required item
- Ensure no extra items are included
- Verify that all required items are packed based on attribute combinations

## Constraints / Guardrails
- Items are required by at most two attributes
- Policy is fixed and does not vary per episode
- The box must contain exactly one unit of each required item
- No items can be removed once packed
- The sealing process must occur only after all required items are packed

## Output
A sealed gift box containing exactly one unit of each required item based on the order's attributes, with no extra items included.
