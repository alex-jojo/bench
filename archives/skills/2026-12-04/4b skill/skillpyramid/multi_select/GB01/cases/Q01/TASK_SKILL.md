# Gift Packing for First Order with Specific Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items based on first_order and other order attributes, then seal the box when complete.

## Possible Strategies
1. Evaluate order attributes to determine required items
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of every required item and no others

## Retrieved Lessons
- Items are required according to at most two of the five attributes (member, first_order, birthday, gift_wrap, courier)
- For first_order = true, pack a (Tea) and b (Cookies)
- For gift_wrap = true, pack d (Tasting sample) and e (Decorative ribbon)
- For courier = true, pack f (Extra cushioning pad)
- For birthday = true, pack c (Birthday card)
- For member = true, pack x (Brand sticker)
- For courier = true, pack y (Coaster)

## Execution Checklist
1. Check order attributes: first_order = true, member = false, birthday = false, gift_wrap = false, courier = false
2. Pack a (Tea) because first_order is true
3. Pack b (Cookies) because first_order is true
4. Verify box contains exactly one unit of each required item (a and b)
5. Seal the box when complete

## Cautions
- This strategy assumes fixed packing policy and may need adjustment if order attributes change
- Items not explicitly tied to attributes (e.g., d, f, x, y) may not be required
- Always verify the box contains exactly the required items before sealing
- If any attribute changes, re-evaluate required items