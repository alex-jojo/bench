# Gift Box Policy (Conditional Items)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (gift_wrap, courier, member) and observed inclusions, delegating conditional item packing to a shared atomic capability.

## Possible Strategies
1. Use conditional-item-pack to handle items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on order attributes
2. Pack items a (Tea), b (Cookies), and d (Tasting sample) as observed in historical records
3. Seal the box only when all required items are included with no extras

## Retrieved Lessons
- conditional-item-pack: Pack items c, e, and f based on order attributes (birthday, gift_wrap, courier)
- multi-select-gb07-r02: Pack items a, b, and d as observed in R02 (no attribute-based rule confirmed)

## Execution Checklist
1. Check if gift_wrap is true (Yes) → pack item e (Decorative ribbon)
2. Check if courier is true (Yes) → pack item f (Extra cushioning pad)
3. Pack items a (Tea), b (Cookies), and d (Tasting sample) as observed inclusions
4. Ensure no unneeded items (c, x, y) are packed
5. Confirm exactly one unit of each required item (a, b, d, e, f)
6. Call seal() when all required items are included with no extras

## Cautions
- Do not assume item requirements based on name matches; verify through attribute checks
- Courier and gift_wrap attributes are critical for this profile
- Avoid packing items x (Brand sticker) and y (Coaster) as they are explicitly excluded
- Only one unit of each required item is allowed

Current observations and environment feedback always override this skill.