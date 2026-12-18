# Gift Box Packing Policy for Courier Members (Profile-27)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift box packing when `gift_wrap` is false but `courier` and `member` are true, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Use core gift wrapping items (a, b, f) when `gift_wrap` is true
2. Adjust for `courier` and `member` attributes when `gift_wrap` is false
3. Exclude items not required by observed attributes
4. Seal only when exactly one unit of each required item is present

## Retrieved Lessons
- From multi-select-gb10-r17: When `gift_wrap` is true, a, b, d, e, f are required
- From pack-a-b-f-for-gift-wrap: Core gift wrapping items a, b, f are required when `gift_wrap` is true
- From multi-select-gb10-r05: When `gift_wrap` is false, pack a if `member` is true and b if `first_order` is false
- From multi-select-gb10-r19: Item f is required when `courier` is true

## Execution Checklist
1. **Check attributes**: Confirm `gift_wrap` is false, `courier` is true, `member` is true
2. **Pack item a (Tea)**: Required when `member` is true (even if `gift_wrap` is false)
3. **Pack item b (Cookies)**: Required when `first_order` is false (current profile satisfies this)
4. **Pack item f (Extra cushioning pad)**: Required when `courier` is true
5. **Verify box contents**: Ensure exactly [a, b, f] with no extras
6. **Call seal()**: Only after confirming correct contents and no additional items

## Cautions
- Do not include items c (Birthday card), d (Tasting sample), e (Decorative ribbon) when `birthday` is false and `gift_wrap` is false
- Avoid adding x (Brand sticker) or y (Coaster) as they have no confirmed requirements in this profile
- Ensure no duplicate packs - each item is added exactly once
- Reserve one call to seal the box after confirming all required items are present

Current observations and environment feedback always override this skill.