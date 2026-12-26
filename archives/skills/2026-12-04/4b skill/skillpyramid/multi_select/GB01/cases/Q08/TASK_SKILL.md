# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, member, first_order, gift_wrap, courier) and enforce sealing rules when the box contains exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes to identify required items:
   - Birthday: Requires birthday card (c)
   - Gift wrap: Requires decorative ribbon (e) if true
   - Courier: Requires extra cushioning pad (f) if true
   - Member: Requires brand sticker (x) if true
   - First order: Requires tea (a) and cookies (b) if true
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- **gift-packing-policy-based-on-order-attributes**: Core policy requiring items based on up to two attributes
- **multi-select-gb01-r12**: Birthday requires birthday card (c) when true
- **multi-select-gb01-r10**: Items are required based on specific attribute combinations

## Execution Checklist
1. Check order attributes:
   - Birthday is true → require birthday card (c)
   - Gift wrap is false → no ribbon (e)
   - Courier is false → no cushioning pad (f)
   - Member is false → no brand sticker (x)
   - First order is false → no tea (a) or cookies (b)
2. Pack exactly one unit of each required item:
   - Pack item c (Birthday card)
3. Seal the box only when:
   - The box contains exactly one unit of each required item
   - No additional items are present

## Cautions
- Policy is fixed: do not add extra items
- Birthday attribute requires at least birthday card (c)
- Gift wrapping may affect ribbon (e) requirements
- Always verify attribute values before packing
- If multiple attributes apply to an item, ensure it's required by at most two
- Sealing is only allowed when the box meets exact requirements
- Current observations and environment feedback always override this skill