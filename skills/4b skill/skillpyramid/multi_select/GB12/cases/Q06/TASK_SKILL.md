# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box when all required items are included once.

## Possible Strategies
1. Evaluate each shelf item against order attributes (birthday, member, first_order, gift_wrap, courier) to determine if it's required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **e (Decorative ribbon)** is required when `gift_wrap` is true.
- **x (Brand sticker)** is required when `courier` is true.
- **f (Extra cushioning pad)** is required when `first_order` is true.
- **a (Tea), b (Cookies)** are required when `member` is true and `first_order` is true.
- **c (Birthday card)** is required when `birthday` is true.
- **d (Tasting sample)** is required when `courier` is true.
- **y (Coaster)** is never required.

## Execution Checklist
1. Check order attributes: `gift_wrap` is true, `member` is true, `first_order` is false, `birthday` is false, `courier` is false.
2. Determine required items:
   - `e` (Decorative ribbon) is required because `gift_wrap` is true.
   - `x` (Brand sticker) is not required because `courier` is false.
   - `f` (Extra cushioning pad) is not required because `first_order` is false.
   - `a` (Tea) and `b` (Cookies) are not required because `first_order` is false.
   - `c` (Birthday card) is not required because `birthday` is false.
   - `d` (Tasting sample) is not required because `courier` is false.
   - `y` (Coaster) is never required.
3. Pack `e` once.
4. Seal the box when it contains exactly one unit of `e` and no other items.

## Cautions
- Ensure only required items are packed.
- Do not add extra items.
- Verify attributes again before sealing.
- The box must contain exactly one unit of each required item and no others.
- The policy applies to all order profiles.