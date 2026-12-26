# Gift-Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for a gift box based on order attributes (member, gift_wrap, etc.) and pack them exactly once before sealing.

## Possible Strategies
1. Evaluate each shelf item against the current order's attributes (member: true, gift_wrap: true, birthday: false, courier: false).
2. Use policy rules from historical records and retrieved skills to determine inclusion/exclusion of items.
3. Pack exactly one unit of each required item, then seal the box.

## Retrieved Lessons
- **multi-select-gb08-r09**: When `gift_wrap` is true, include `e` (Decorative ribbon) and exclude `d` (Tasting sample). 
- **multi-select-gb08-r19**: When `member` is true, include `a` (Tea), `b` (Cookies), and `d` (Tasting sample). However, this conflicts with `r09`'s exclusion of `d` when `gift_wrap` is true.
- **multi-select-gb08-r10**: Include `a` and `b` when `member` is true, and exclude `d` when `gift_wrap` is true (as per `r09`).
- **multi-select-gb08-r11**: Confirm `a` and `b` are required when `member` is true and `gift_wrap` is true.

## Execution Checklist
1. Check `member` is true → Include `a` (Tea), `b` (Cookies).
2. Check `gift_wrap` is true → Include `e` (Decorative ribbon), exclude `d` (Tasting sample).
3. Check `birthday` is false → Exclude `c` (Birthday card).
4. Check `courier` is false → Exclude `f` (Extra cushioning pad).
5. Do not include `x` (Brand sticker) or `y` (Coaster) as no evidence of requirement in this profile.
6. Pack exactly one unit of `a`, `b`, and `e`.
7. Seal the box when all required items are present and no unneeded items are included.

## Cautions
- Do not assume item inclusion based on names (e.g., "Birthday card" is excluded when `birthday` is false).
- Conflicting rules (e.g., `d` inclusion in `r19` vs. exclusion in `r09`) must be resolved by prioritizing `r09`'s explicit exclusion when `gift_wrap` is true.
- Courier-related items (e.g., `f`) are excluded when `courier` is false.
- Ensure no extra copies of items are packed (e.g., only one unit of each required item).

Current observations and environment feedback always override this skill.