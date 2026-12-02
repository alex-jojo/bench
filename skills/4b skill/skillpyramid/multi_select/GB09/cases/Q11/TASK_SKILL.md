# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the store's fixed packing policy to pack exactly one unit of each required shelf item based on order attributes (birthday, courier, gift_wrap, member, first_order) and seal the box when complete.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine if it is required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Items are required by at most two attributes. Required items include: a (Tea), b (Cookies), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster) when member is true, courier is true, and gift_wrap is true.
- **multi-select-gb09-r17**: Courier and gift_wrap true require a, b, f; courier true requires d, e, f, y; gift_wrap true requires e, x, y.
- **multi-select-gb09-r06**: Courier true requires d, e, f, y; member true requires a, b, d, x.

## Execution Checklist
1. Check order attributes: member is true, courier is true, gift_wrap is true, birthday is false, first_order is false.
2. Pack a (Tea) - required by member and gift_wrap.
3. Pack b (Cookies) - required by member and gift_wrap.
4. Pack d (Tasting sample) - required by member and courier.
5. Pack e (Decorative ribbon) - required by gift_wrap and courier.
6. Pack f (Extra cushioning pad) - required by courier.
7. Pack x (Brand sticker) - required by member and gift_wrap.
8. Pack y (Coaster) - required by gift_wrap and courier.
9. Seal the box after confirming exactly one unit of each required item (a, b, d, e, f, x, y) is present.

## Cautions
- Ensure items are only packed if they meet the criteria.
- Do not add extra items or seal prematurely.
- Verify that the box contains exactly one unit of each required item before sealing.
- Current observations and environment feedback always override this skill.