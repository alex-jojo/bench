# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional rules based on order attributes (birthday, member, courier) and seal it with exactly one unit of each required item.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes using the store's fixed policy.
2. Pack exactly one unit of each item required by the policy.
3. Seal the box only after all required items are packed and no extraneous items are present.

## Retrieved Lessons
- Include "Birthday card" (item c) when "birthday" is true (from multi-select-gb04-r08).
- Confirm "Birthday card" is included for birthday=true profiles (from multi-select-gb04-r11).
- Verify conditional logic for birthday=true and member=true profiles (from multi-select-gb04-r15).

## Execution Checklist
1. Check if `birthday` is true: If yes, pack item c (Birthday card).
2. Check if `first_order` is false: If yes, pack item a (Tea).
3. Check if `member` is true: If yes, pack item b (Cookies).
4. Check if `courier` is true: If yes, pack item f (Extra cushioning pad).
5. Ensure no other items (d, e, x, y) are packed as they are not required by current attributes.
6. Seal the box only when exactly one unit of each required item (a, b, c, f) is present and no extraneous items are included.

## Cautions
- Do not add items not explicitly required by the policy (e.g., d, e, x, y).
- Verify that the box is sealed only after all required items are packed.
- Avoid assuming additional rules not specified in the policy (e.g., no automatic inclusion of gift wrap items when `gift_wrap` is false).

Current observations and environment feedback always override this skill.