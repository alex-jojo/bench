---
name: gift-box-packing-by-attributes
description: |
  Abstract skill for conditionally packing gift items based on order attributes
---

# Gift Box Packing Based on Order Attributes

## Purpose
Determine which items to include in a gift box using conditional rules tied to order attributes like birthday, gift wrapping, and customer status.

## When to Use
- When packing a gift box for an order with defined attributes
- When following attribute-driven inclusion rules for items

## Inputs / Expected Context
- Order attributes: birthday, gift_wrap, first_order, member, courier
- Shelf inventory of items (a-f, x, y)
- Task success criteria (exact item counts, no extras)

## Workflow
1. **Evaluate attributes**: Check `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` values.
2. **Conditional inclusion**:
   - Pack `c` (Birthday card) if `birthday`=true
   - Pack `e`/`f` (Ribbon/Padding) if `gift_wrap`=true
   - Pack `a`/`b` (Tea/Cookies) if `first_order`=true
   - Pack `b`/`a` (Cookies/Tea) if `member`=true
   - Pack `f` (Padding) if `courier`=true
3. **Avoid extras**: Ensure no unneeded items are added
4. **Seal** the box only after confirming exact item counts match required rules

## Verification
- Confirm all required items are included (rewarded first packs)
- Ensure no unneeded items are present
- Validate attribute-to-item mappings against historical patterns

## Constraints / Guardrails
- Rules are attribute-specific and may vary by customer profile
- Cannot infer rules from single examples
- Must follow exact item count requirements
- Does not handle untested item combinations

## Output
- Sealed box with exactly one unit of every required item
- No extra items
- Attribute-based inclusion pattern preserved
