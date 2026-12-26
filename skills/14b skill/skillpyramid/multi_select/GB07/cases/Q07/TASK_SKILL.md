# Gift Box Packing Policy (Profile-11)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (courier, gift_wrap) and observed inclusions for profile-11, delegating conditional item packing to a shared atomic skill.

## Possible Strategies
1. Use conditional logic to pack items e (Decorative ribbon) and f (Extra cushioning pad) based on gift_wrap and courier attributes.
2. Pack observed items a (Tea), b (Cookies), and d (Tasting sample) as required by profile-specific rules.
3. Seal the box when all required items are included and no unneeded items are present.

## Retrieved Lessons
- conditional-item-pack: Packs items c, e, f based on order attributes (birthday, gift_wrap, courier)
- multi-select-gb07-r02: Uses conditional-item-pack for profile-specific packing and includes observed items a, b, d
- multi-select-gb07-r13: Applies gift-packing rules with conditional item logic and ensures no unneeded items

## Execution Checklist
1. Check if gift_wrap is true (it is) → pack item e (Decorative ribbon)
2. Check if courier is true (it is) → pack item f (Extra cushioning pad)
3. Pack observed items a (Tea), b (Cookies), and d (Tasting sample) as required by profile-specific rules
4. Ensure no unneeded items (c, x, y) are packed
5. Verify only one unit of each required item is included
6. Seal the box when all requirements are met

## Cautions
- Do not assume item necessity based on names alone (e.g., "Birthday card" is not needed here)
- Verify attribute dependencies for each item (e.g., item e is only needed if gift_wrap is true)
- Ensure only one unit of each required item is packed
- Confirm sealing occurs only when all requirements are met (a, b, d, e, f included; c, x, y excluded)

Current observations and environment feedback always override this skill.