# Gift-Box Packing Policy for Birthday Orders (First-Time Members)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time members with birthday orders, including required items based on attribute checks.

## Possible Strategies
1. Use attribute-based inclusion rules from retrieved skills
2. Prioritize items confirmed by reward data in historical attempts
3. Avoid unneeded items based on observed failures

## Retrieved Lessons
- **multi-select-gb08-r20** confirms items a (Tea) and b (Cookies) are required for first-time members (`first_order`: true, `member`: true)
- **multi-select-gb08-r09** confirms item c (Birthday card) is required when `birthday`: true
- **multi-select-gb08-r03** shows that items x (Brand sticker), y (Coaster), and e (Decorative ribbon) are not required when `gift_wrap`: false

## Execution Checklist
1. Confirm `first_order`: true and `member`: true → pack item a (Tea) and b (Cookies)
2. Confirm `birthday`: true → pack item c (Birthday card)
3. Confirm `gift_wrap`: false → exclude items d, e, x, y
4. Confirm `courier`: false → exclude item f
5. Pack each required item exactly once
6. Seal the box only when containing [a, b, c] with no duplicates or extras

## Cautions
- Do not assume item requirements based on names (e.g., "Birthday card" does not automatically mean inclusion)
- Courier-related items (f) are not needed here (`courier`: false)
- Verify final box matches exactly [a, b, c] with no additional items
- Historical failures show that adding unneeded items (like x or y) results in zero reward

Current observations and environment feedback always override this skill.