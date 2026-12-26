---
name: gift-packing-attribute-combinations
description: |
  High-level abstraction of gift packing based on attribute-driven item inclusion
---

# Gift Packing Based on Attribute Combinations

## Purpose
Provides a framework for determining which items to pack based on combinations of order attributes, adhering to the policy of using up to two attributes per item.

## When to Use
When packing a gift box and needing to determine which items to include based on customer order attributes (member, birthday, first_order, gift_wrap, courier).

## Inputs / Expected Context
- Order attributes: member (boolean), birthday (boolean), first_order (boolean), gift_wrap (boolean), courier (boolean)
- Shelf items with defined inclusion rules based on attribute combinations

## Workflow
1. Identify all item inclusion rules that apply to the current order attributes
2. For each item, determine if it should be packed based on:
   - Single attribute match (e.g., "member is true")
   - Combinations of two attributes (e.g., "birthday and gift_wrap are true")
3. Pack exactly one unit of each item that meets the inclusion criteria
4. Seal the box only when it contains exactly one unit of every required item and no others

## Verification
- Confirm the box contains exactly one unit of each required item
- Ensure no unneeded items are included
- Verify no items are missing that should be included based on attribute combinations

## Constraints / Guardrails
- Use combinations of up to two attributes per item
- No item may be removed once packed
- Follow the policy of packing exactly one unit per required item
- Avoid packing items that are never required under any attribute combination

## Output
A sealed gift box containing exactly one unit of each item required by the current order attributes, packed according to the attribute-driven inclusion rules.
