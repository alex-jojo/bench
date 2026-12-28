# Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The packing is determined by the order attributes: member and gift_wrap.

## Possible Strategies
1. Identify required items based on the order attributes (member and gift_wrap).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-packing**: Maps attributes to items (member → a, b, f, x; gift_wrap → e, y, f).
- **multi-select-gb06-r04**: Confirms x is required when member is true, and e, y, f are required when gift_wrap is true.
- **multi-select-gb06-r20**: Validates a and b are required when gift_wrap is true, aligning with member's requirements.

## Execution Checklist
1. Check order attributes: member is true, gift_wrap is true.
2. Pack items required by member: a (Tea), b (Cookies), f (Extra cushioning pad), x (Brand sticker).
3. Pack items required by gift_wrap: e (Decorative ribbon), y (Coaster), f (Extra cushioning pad).
4. Ensure f is packed only once (required by both member and gift_wrap).
5. Verify the box contains exactly one unit of each required item: a, b, e, f, x, y.
6. Seal the box when the box contains exactly the required items and no extras.

## Cautions
- Avoid over-packing by ensuring each item is required by at most two attributes.
- Do not include items not explicitly required by the current attributes (e.g., c (Birthday card) is not required here).
- Current environment feedback always overrides this skill.