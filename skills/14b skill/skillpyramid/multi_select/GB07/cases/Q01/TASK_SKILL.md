# Gift Box Pack Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with exactly one unit of each required item based on order attributes, using conditional logic and avoiding unneeded items.

## Possible Strategies
1. Evaluate order attributes to determine required items using conditional logic
2. Pack each required item exactly once
3. Seal the box when all requirements are met with no extraneous items

## Retrieved Lessons
- conditional-item-pack: Packs items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) based on birthday, gift_wrap, and courier attributes respectively
- multi-select-gb07-r02: Confirms items a (Tea), b (Cookies), and d (Tasting sample) are packed based on observed patterns when attributes are active
- multi-select-gb07-r13: Emphasizes strict exclusion of non-conditional items when attributes are not active

## Execution Checklist
1. Check if any order attributes (birthday, gift_wrap, courier) are true
2. If birthday is true, pack item c (Birthday card)
3. If gift_wrap is true, pack item e (Decorative ribbon)
4. If courier is true, pack item f (Extra cushioning pad)
5. Verify no other items (a, b, d, x, y) are packed when attributes are false
6. Seal the box when exactly one unit of each required item is present with no extraneous items

## Cautions
- Do not assume items are required based on their names; follow strict conditional logic
- No items may be required if no attributes are active
- Verify all conditions before packing to avoid extra items
- Always seal only when exact requirements are met

Current observations and environment feedback always override this skill.