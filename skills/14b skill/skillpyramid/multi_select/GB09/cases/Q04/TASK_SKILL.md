# Gift Box Requirement Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for packing based on the store's fixed policy and current order attributes (birthday, member, first_order, gift_wrap, courier).

## Possible Strategies
Evaluate each shelf item against the order attributes using the store's policy rules, which may require items based on at most two attributes. Use the pack-extra-cushioning-pad-for-courier skill when courier delivery is required.

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Requires item f (Extra cushioning pad) when courier delivery is true.
- **multi-select-gb09-r07**: Gift wrapping (gift_wrap) may influence item selection, but no direct mapping is confirmed.
- **multi-select-gb09-r16**: Items a (Tea) and b (Cookies) are required when first_order is true; other items like c, d, e, x, y are not required under certain conditions.

## Execution Checklist
1. **Check order attributes**:
   - `courier`: false → Do not include item f (Extra cushioning pad).
   - `first_order`: false → Do not include items a (Tea) and b (Cookies).
   - `birthday`: false → Do not include item c (Birthday card).
   - `gift_wrap`: true → No explicit rule confirms item requirements, so avoid assumptions.
   - `member`: false → No known item requirements.

2. **Avoid unneeded items**:
   - Based on historical records, items like d (Tasting sample), e (Decorative ribbon), x (Brand sticker), and y (Coaster) are not required when `birthday`, `gift_wrap`, or `courier` are false.

3. **Seal the box**:
   - Only when the box contains exactly one unit of every required item (none identified in this case) and no extras.

## Cautions
- Do not assume items are required based solely on attribute names (e.g., "gift wrap" does not automatically require decorative items).
- The store's policy may have non-intuitive requirements that must be strictly followed.
- Historical records indicate that including unneeded items (e.g., e, x, y) can lead to task failure.

Current observations and environment feedback always override this skill.