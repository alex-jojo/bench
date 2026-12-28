# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs items according to specific order attributes when their conditions are met.

## Possible Strategies
1. **Identify required items** based on order attributes (birthday, first_order).
2. **Pack exactly one unit** of each required item.
3. **Seal the box** when all required items are packed and no extras are present.

## Retrieved Lessons
- **attribute-driven-packing**: Item selection based on order attributes (birthday, first_order).
- **multi-select-gb06-r05**: a (Tea) and b (Cookies) are required if first_order is true.
- **multi-select-gb06-r20**: c (Birthday card) is required if birthday is true.

## Execution Checklist
- **Check order attributes**: birthday is true, first_order is true.
- **Pack a (Tea)**: Required for first_order.
- **Pack b (Cookies)**: Required for first_order.
- **Pack c (Birthday card)**: Required for birthday.
- **Pack d (Tasting sample)**: Required for first_order (confirmed by multi-select-gb06-r05).
- **Seal** the box after confirming exactly one unit of each required item (a, b, c, d) and no extras.

## Cautions
- Policy may differ from expectations; not all attribute-matching items are required.
- Ensure no extra items are packed beyond the required ones.
- Current environment feedback always overrides this skill.