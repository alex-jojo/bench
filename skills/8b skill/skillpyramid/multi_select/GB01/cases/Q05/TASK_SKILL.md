# Gift Box Packing Conditional Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift wrapping based on order attributes, pack exactly one unit of each required shelf item, and seal the box when complete.

## Possible Strategies
1. Evaluate order attributes (birthday, gift_wrap, etc.) to identify required items
2. Pack one unit of each required item from the shelf
3. Seal the box when all required items are included and no extras exist

## Retrieved Lessons
- **Item `a` (Tea):** Required if `member` is false OR `first_order` is true. Since `member` is false, Tea is required.
- **Item `b` (Cookies):** Required if `gift_wrap` is false. Since `gift_wrap` is false, Cookies are required.
- **Items `c` (Birthday card), `e` (Decorative ribbon), `f` (Extra cushioning pad):** Not required as their conditions (birthday, gift_wrap, courier) are all false.
- **Items `d` (Tasting sample), `x` (Brand sticker), `y` (Coaster):** No conditions trigger their inclusion in this profile.

## Execution Checklist
- Check order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
- Pack `a` (Tea) because `member` is false
- Pack `b` (Cookies) because `gift_wrap` is false
- Ensure no other items are packed
- Seal the box when exactly `a` and `b` are present

## Cautions
- Assumes all attributes not explicitly marked in the current profile are false
- Verify item conditions against the current profile's attributes
- Do not include items not explicitly required by the conditions
- Reserve one call to seal the box after confirming required items