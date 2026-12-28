---
name: gift-box-packing-policy
description: |
  High-level framework for determining required items and sealing conditions based on order attributes
---

# Gift Box Packing Policy

## Purpose
Provides a unified framework for determining required items and sealing conditions based on order attributes, ensuring consistency across all implementations.

## When to Use
When packing a gift box for an order with attributes: first_order, gift_wrap, birthday, member, courier.

## Inputs / Expected Context
- Order attributes: first_order (boolean), gift_wrap (boolean), birthday (boolean), member (boolean), courier (boolean)
- Fixed packing policy: items are packed based on attribute conditions, sealed only when exactly one unit of each required item is present

## Workflow
1. Determine required items based on attribute conditions:
   - Use attribute combinations to select required items (e.g., first_order → Tea, gift_wrap → Cookies/ribbon/sticker)
   - Items are always packed once their condition is met, even if multiple attributes apply
   - Unneeded items are never packed

2. Seal the box only when:
   - Exactly one unit of each required item is present
   - No other items are in the box
   - All required items have been packed once

## Verification
- Check box contents after each pack
- Confirm exactly one unit of each required item
- Ensure no extra items are present
- Seal only when all conditions are met

## Constraints / Guardrails
- No item can be removed once packed
- Sealing is mandatory only when all required items are present once
- Attribute conditions take precedence over item-specific rules
- Policy is fixed and consistent across all implementations

## Output
A sealed gift box containing exactly one unit of each required item, determined by the order attributes and fixed packing policy
