# Gift Box Packing Policy for Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for this order and seal the box based on the order attributes: member, gift_wrap, first_order, birthday, and courier.

## Possible Strategies
1. **Evaluate each shelf item against the order attributes** (member, gift_wrap, first_order, birthday, courier) to determine if it is required.
2. **Pack items based on the fixed packing policy** that links items to at most two attributes.
3. **Seal the box** only when it contains exactly one unit of each required item and no other items.

## Retrieved Lessons
- **member is true** → require **a (Tea)** and **x (Brand sticker)**.
- **gift_wrap is true** → require **e (Decorative ribbon)** and **f (Extra cushioning pad)**.
- **first_order is false** → **b (Cookies)** and **d (Tasting sample)** are not required.
- **birthday is false** → **c (Birthday card)** is not required.
- **courier is false** → **y (Coaster)** is not required.

## Execution Checklist
- **Check order attributes**: member = true, gift_wrap = true, first_order = false, birthday = false, courier = false.
- **Pack a (Tea)**: Required due to member being true.
- **Pack e (Decorative ribbon)**: Required due to gift_wrap being true.
- **Pack f (Extra cushioning pad)**: Required due to gift_wrap being true.
- **Pack x (Brand sticker)**: Required due to member being true.
- **Seal the box** after confirming exactly one unit of each required item (a, e, f, x) is present.

## Cautions
- **Do not pack items** not explicitly required by the attributes (e.g., b, d, c, y).
- **Ensure no extra items** are included beyond those required by the attributes.
- **Environmental feedback** may override the fixed policy, so adapt based on real-time observations.
- **Verify** that the sealed box contains exactly the required items with no extras or missing items.