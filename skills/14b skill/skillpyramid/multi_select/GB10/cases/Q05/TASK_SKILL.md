# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes (birthday, gift_wrap, member) using a reusable policy for item selection.

## Possible Strategies
Evaluate order attributes using the conditional-item-inclusion policy to determine required items, then pack each required item exactly once and seal the box.

## Retrieved Lessons
- conditional-item-inclusion: Use order attributes to determine item inclusion (birthday → c, gift_wrap → e)
- multi-select-gb10-r13: Apply profile-specific conditional logic for gift box packing
- multi-select-gb10-r16: Verify strict adherence to conditional rules even with untested attributes like member status

## Execution Checklist
1. Check order attributes: birthday (true), gift_wrap (true), member (true), first_order (false), courier (false)
2. Apply conditional rules:
   - Include item c (Birthday card) because birthday is true
   - Include item e (Decorative ribbon) because gift_wrap is true
   - Exclude items a, b, d, f, x, y as they are not required by current attributes
3. Pack each required item exactly once using `pack(item)`
4. Seal the box with `seal()` only when all required items are included and no extras

## Cautions
- Do not include items not explicitly required by the conditional rules (e.g., d, x, y)
- Verify exactly one unit of each required item is included
- Member status (true) is present but not currently linked to any item inclusion rules
- Ensure no assumptions about item inclusion beyond the tested conditions

Current observations and environment feedback always override this skill.