---
name: attribute-driven-gift-packing-policy
description: |
  High-level framework for packing gift boxes based on fixed rules derived from order attributes like birthday, member status, first purchase, gift wrapping, and delivery method.
---

# Attribute-Driven Gift Packing Policy

## Purpose
A general framework for packing gift boxes according to fixed rules derived from order attributes rather than fixed item lists.

## When to Use
When packing a gift box that requires items to be selected based on specific order attributes rather than fixed item lists.

## Inputs / Expected Context
- Order attributes: birthday (boolean), member (boolean), first_order (boolean), gift_wrap (boolean), courier (boolean)

## Workflow
1. Evaluate each order attribute to determine required items
2. Pack items according to the fixed policy:
   - Tea (a) when first_order is true or member is true
   - Cookies (b) when first_order is true or member is true
   - Birthday card (c) when birthday is true
   - Tasting sample (d) when courier is true
   - Decorative ribbon (e) when gift_wrap is true
   - Extra cushioning pad (f) when courier is true
   - Brand sticker (x) when member is true
   - Coaster (y) when courier is true
3. Seal the box only after confirming it contains exactly one unit of each required item and no extras

## Verification
- Box contains exactly one unit of each required item
- No extra items are packed
- Sealing occurs only after all required items are confirmed

## Constraints / Guardrails
- Policy is fixed and not subject to change
- Items are only packed based on explicitly defined attribute conditions
- No item is required unless explicitly tied to an attribute
- Sealing is mandatory after final verification

## Output
A sealed gift box containing exactly one unit of each item required by the order attributes, with no additional items
