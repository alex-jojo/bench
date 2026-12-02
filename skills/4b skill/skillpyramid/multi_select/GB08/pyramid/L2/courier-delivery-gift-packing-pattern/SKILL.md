---
name: courier-delivery-gift-packing-pattern
description: |
  A high-level pattern for courier delivery gift packing that integrates attribute-driven item selection based on customer attributes.
---

# Courier Delivery Gift Packing Pattern

## Purpose
Provides a reusable framework for packing gifts via courier delivery, incorporating attribute-based item selection based on customer attributes like birthday, first_order, member, and gift_wrap.

## When to Use
- When courier delivery is true
- When additional items are required based on customer attributes (birthday, first_order, member, gift_wrap)
- For tasks requiring a sealed box with exactly one unit of each required item

## Inputs / Expected Context
- Courier delivery status
- Customer attributes (birthday, first_order, member, gift_wrap)
- Shelf items available for packing

## Workflow
1. Use base courier items (a: Tea, b: Cookies, f: Extra cushioning pad) when courier delivery is true.
2. Add conditional items based on customer attributes:
   - Birthday card (c) if birthday is true
   - Decorative ribbon (e) if gift_wrap is true
   - Brand sticker (x) if member is true
   - Coaster (y) if gift_wrap is true
3. Ensure all required items are packed exactly once and no extras are included.
4. Seal the box only when the final contents match the required item list.

## Verification
- Confirm the box contains exactly one unit of each required item
- Ensure no unneeded items (d: Tasting sample, x: Brand sticker, y: Coaster) are included
- Validate that all attribute-based additions are correctly applied

## Constraints / Guardrails
- Only applicable when courier delivery is true
- Attribute-based additions are optional and depend on specific conditions
- Must follow the store's fixed packing policy
- No item removal once packed

## Output
A sealed box containing exactly one unit of each required item based on courier delivery status and customer attributes, with no extras or missing items.
