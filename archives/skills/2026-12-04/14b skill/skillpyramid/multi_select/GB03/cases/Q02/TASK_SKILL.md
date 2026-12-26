# Gift Box Packing for First-Time Birthday Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items required by birthday and first_order attributes, ensuring exactly one unit of each required item with no extras.

## Possible Strategies
Evaluate shelf items against birthday and first_order attributes using conditional inclusion rules from retrieved skills. Prioritize items explicitly required by these attributes.

## Retrieved Lessons
- multi-select-gb03-r13: Birthday attribute triggers inclusion of `c` (Birthday card) and conditional inclusion of `e` (Ribbon)
- multi-select-gb03-r17: First_order profile requires base items `a` (Tea) and `b` (Cookies) when applicable
- multi-select-gb03-r12: First_order with gift_wrap triggers additional items `a`, `b`, and `d` (Tasting sample)

## Execution Checklist
1. Confirm `birthday: true` and `first_order: true` from order attributes
2. Pack one unit of `c` (Birthday card) for birthday attribute
3. Pack one unit of `b` (Cookies) for first_order attribute
4. Pack one unit of `d` (Tasting sample) for first_order attribute
5. Verify no other items are required by current attributes
6. Seal the box when all required items are packed

## Cautions
- Do not include `a` (Tea) unless `member: true` or explicitly required by profile
- Avoid decorative items like `e` (Ribbon) unless `gift_wrap: true`
- First_order may require special items not explicitly listed in this profile
- Verify shelf availability of required items before packing

Current observations and environment feedback always override this skill.