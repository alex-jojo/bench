# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and pack exactly one unit of each required shelf item based on order attributes (birthday, courier, first_order, gift_wrap, member) using conditional item inclusion rules. Seal the box only when all required items are included.

## Possible Strategies
1. **Check order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true.
2. **Apply conditional rules**:
   - **Item c (Birthday card)**: Required due to `birthday` being true.
   - **Item e (Decorative ribbon)**: Required due to `gift_wrap` being true.
   - **Item f (Extra cushioning pad)**: Required due to `courier` being true.
   - **Item a (Tea)**: Required due to `member` and `first_order` being true (from historical patterns).
   - **Item b (Cookies)**: Required due to `first_order` being true (from historical patterns).
   - **Item d (Tasting sample)**: Required due to `first_order` being true (from historical patterns).
3. **Exclude unlisted items**: Do not include x (Brand sticker) or y (Coaster) as they are not required in this profile.

## Retrieved Lessons
- **conditional-item-inclusion**: Items c, e, and f are required when their corresponding attributes (birthday, gift_wrap, courier) are true.
- **multi-select-gb01-r11**: Items a and b are required when member and first_order are true.
- **multi-select-gb01-r05**: Item d is required when first_order is true.

## Execution Checklist
1. **Pack item `c` (Birthday card)**: Required due to `birthday` being true.
2. **Pack item `e` (Decorative ribbon)**: Required due to `gift_wrap` being true.
3. **Pack item `f` (Extra cushioning pad)**: Required due to `courier` being true.
4. **Pack item `a` (Tea)**: Required due to `member` and `first_order` being true.
5. **Pack item `b` (Cookies)**: Required due to `first_order` being true.
6. **Pack item `d` (Tasting sample)**: Required due to `first_order` being true.
7. **Seal the box**: Only after confirming all required items are present (no extras, no omissions).

## Cautions
- **Avoid including unlisted items**: x (Brand sticker) and y (Coaster) are not required in this profile.
- **Verify attribute conditions**: Ensure all required items align with the current order attributes.
- **Reserve one call for sealing**: Ensure exactly 6 pack calls and 1 seal call are used (total 7 calls).
Current observations and environment feedback always override this skill.