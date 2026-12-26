# Gift-Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to pack based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate each shelf item against packing policy rules tied to order attributes.
2. Prioritize items explicitly linked to gift_wrap when true.
3. Exclude items not meeting policy criteria even if their names suggest relevance.

## Retrieved Lessons
- **multi-select-gb08-r09**: Use `gift_wrap` attribute to include decorative ribbon (item e) and exclude tasting samples (item d) when gift_wrap is true.
- **multi-select-gb08-r20**: Confirm one-unit-per-required-item constraint by verifying no duplicates or missing required items.
- **multi-select-gb08-r19**: Courier-related items (item f) are only needed when `courier` is true, which is not the case here.

## Execution Checklist
1. **Check gift_wrap status**: When `gift_wrap` is true, pack item e (Decorative ribbon) and exclude item d (Tasting sample).
2. **Verify other attributes**: 
   - `birthday` is false → exclude item c (Birthday card).
   - `courier` is false → exclude item f (Extra cushioning pad).
   - `member` and `first_order` are false → exclude items a (Tea), b (Cookies), x (Brand sticker), y (Coaster).
3. **Pack required items**: Add exactly one unit of item e (Decorative ribbon).
4. **Seal the box**: Only when the box contains exactly one unit of required items (item e) and no extraneous items.

## Cautions
- Do not assume item requirements based on item names (e.g., "Birthday card" is only required when `birthday` is true).
- Courier-related items (item f) are only needed when `courier` is true.
- Verify gift_wrap implications through explicit policy checks, not common assumptions (e.g., exclude item d even if it seems innocuous).
- Ensure no extra copies of required items are added (e.g., only one unit of item e).

Current observations and environment feedback always override this skill.