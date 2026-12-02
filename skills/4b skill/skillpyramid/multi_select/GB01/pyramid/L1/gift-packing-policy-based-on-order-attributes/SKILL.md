---
name: gift-packing-policy-based-on-order-attributes
description: |
  Abstract skill that determines required gift items based on order attributes (member, first_order, birthday, gift_wrap, courier) and enforces sealing rules.
---

# Gift Packing Policy Based on Order Attributes

## Purpose
Provides a high-level framework for determining which gift items to pack based on order attributes and enforcing correct sealing procedures.

## When to Use
When packing a gift box for an order with defined attributes (member, first_order, birthday, gift_wrap, courier).

## Inputs / Expected Context
- Order attributes: member (boolean), first_order (boolean), birthday (boolean), gift_wrap (boolean), courier (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. For each shelf item, evaluate if it is required based on the order attributes:
   - Items are required according to at most two of the five attributes
   - Use the following attribute mappings:
     - a (Tea): member, first_order, gift_wrap
     - b (Cookies): member, first_order, gift_wrap
     - c (Birthday card): birthday
     - d (Tasting sample): gift_wrap, courier
     - e (Decorative ribbon): gift_wrap
     - f (Extra cushioning pad): courier
     - x (Brand sticker): member, courier
     - y (Coaster): courier
2. Pack items that meet their required conditions
3. Seal the box only when it contains exactly one unit of each required item and no others

## Verification
- Confirm the box contains exactly the required items (one unit each)
- Ensure no extra items are packed
- Verify sealing occurs only after all required items are packed

## Constraints / Guardrails
- Items must be required by at most two attributes
- Sealing is only allowed when the box meets the exact requirements
- No item can be removed once packed
- All packing decisions must follow the attribute-based rules

## Output
A sealed gift box containing exactly one unit of each required item based on the order attributes
