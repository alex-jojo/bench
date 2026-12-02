# Gift Packing for Profile-23

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, first_order, member) and seal the box.

## Possible Strategies
1. Evaluate each shelf item against the current order attributes.
2. Pack items required by at most two attributes: birthday, first_order, member.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Items are required by at most two attributes. Birthday requires c (Birthday card), first_order requires a (Tea), b (Cookies), d (Tasting sample), member requires a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker).
- **multi-select-gb09-r16**: For first_order, a and b are required. Member status adds x (Brand sticker).

## Execution Checklist
1. **Check attributes**: birthday is true, first_order is true, member is true.
2. **Pack a (Tea)**: Required by first_order and member.
3. **Pack b (Cookies)**: Required by first_order and member.
4. **Pack c (Birthday card)**: Required by birthday.
5. **Pack d (Tasting sample)**: Required by first_order and member.
6. **Pack x (Brand sticker)**: Required by member.
7. **Seal** the box only after confirming exactly one unit of each required item (a, b, c, d, x) is present.

## Cautions
- Avoid packing extra items (e.g., e, f, y) unless required by multiple attributes.
- Verify that all required items are packed once and no duplicates are added.
- Current observations and environment feedback always override this skill.