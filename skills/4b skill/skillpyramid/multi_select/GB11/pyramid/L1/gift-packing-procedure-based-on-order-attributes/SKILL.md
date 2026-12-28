---
name: gift-packing-procedure-based-on-order-attributes
description: |
  High-level guide for attribute-driven gift packing and sealing
---

# Gift Packing Procedure Based on Order Attributes

## Purpose
A standardized workflow for packing gifts based on order attributes (member, first_order, birthday, gift_wrap, courier) and sealing only when the box contains exactly one unit of each required item.

## When to Use
- When packing gifts for orders with defined attributes
- When sealing boxes according to strict packing rules
- When multiple attribute combinations require different item selections

## Inputs / Expected Context
- Order attributes: member, first_order, birthday, gift_wrap, courier
- Shelf inventory with item IDs and names
- Packing rules defined by attribute combinations
- Sealing conditions requiring exact item counts

## Workflow
1. **Attribute Analysis**: Identify required items based on order attributes (e.g., member=true requires cookies, courier=true requires cushioning pads)
2. **Item Selection**: Pack items according to attribute-driven rules (e.g., birthday=true requires birthday card, gift_wrap=true requires ribbon)
3. **Quantity Control**: Ensure exactly one unit of each required item is packed
4. **Sealing Check**: Seal only when box contains exactly one unit of each required item and no extras
5. **Validation**: Verify sealed box matches required item counts and no unneeded items

## Verification
- Confirmed sealing when box contains exactly one unit of each required item
- No extra items in sealed box
- No missing required items in sealed box
- Task_success status confirmed through reward system

## Constraints / Guardrails
- Items are required based on attribute combinations, not item names
- No item removal after packing
- Sealing only allowed when exact item counts are met
- Fixed packing rules apply across all attribute combinations
- Unneeded items in failed attempts do not count as successful

## Output
A sealed gift box containing exactly one unit of each required item based on order attributes, with no extra or missing items
