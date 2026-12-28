---
name: attribute-based-item-selection-and-sealing
description: |
  Uses order attributes to determine required items and seals when exactly one unit of each is packed.
---

# Attribute-Based Item Selection and Sealing

## Purpose
Determines required items based on order attributes and seals the box when exactly one unit of each required item is packed.

## When to Use
When evaluating order attributes (birthday, member, first_order, gift_wrap, courier) to select items and finalize packing.

## Inputs / Expected Context
- Order attributes: birthday (boolean), member (boolean), first_order (boolean), gift_wrap (boolean), courier (boolean)
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. Check order attributes to identify required items (e.g., member=true → pack a, b; courier=true → pack d, f, y).
2. Pack items based on attribute conditions (e.g., gift_wrap=true → pack e, c if applicable).
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
- Confirm box contains exactly one unit of each required item.
- Ensure no extra items are packed beyond required ones.

## Constraints / Guardrails
- Items are required based on at most two attributes.
- Sealing is only allowed when the box meets the exact item count criteria.
- No item can be removed once packed.

## Output
A sealed box containing exactly one unit of each required item, determined by the order attributes.
