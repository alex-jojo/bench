# Gift Packing Based on Attribute Combinations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for courier delivery with birthday, member, first_order, and gift_wrap attributes set to true.

## Possible Strategies
1. Identify required items based on attribute combinations:
   - Birthday (true): Include birthday card (c)
   - Gift wrap (true): Include decorative ribbon (e), tasting sample (d), extra cushioning pad (f), and coaster (y)
   - Member (true) and first_order (true): Include tea (a), cookies (b), tasting sample (d), decorative ribbon (e), extra cushioning pad (f), and coaster (y)
   - Courier (true): Include coaster (y)
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-attribute-combinations**: Maps attributes to required items using policy rules.
- **multi-select-gb07-r06**: Requires birthday card (c), decorative ribbon (e), tasting sample (d), and extra cushioning pad (f) for birthday, gift wrap, and courier.
- **multi-select-gb07-r19**: Requires tea (a), cookies (b), tasting sample (d), decorative ribbon (e), extra cushioning pad (f), and coaster (y) for member and first_order.

## Execution Checklist
- Confirm all required items (a, b, c, d, e, f, y) are packed once.
- Ensure no unneeded items are included.
- Verify the box contains exactly one unit of each required item.
- Call seal() only after confirming the box meets the criteria.

## Cautions
- Overlapping attribute requirements may lead to redundant items (e.g., tasting sample (d) is required by both gift wrap and member/first_order).
- Verify item inclusion against policy rules to avoid extra copies or missing items.
- Current environment feedback always overrides this skill.