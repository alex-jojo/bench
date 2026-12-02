# Gift Box Packing Policy Override (No Active Flags)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack required items based on order attributes when no flags are active (birthday: false, member: false, first_order: false, gift_wrap: false, courier: false)

## Possible Strategies
1. Evaluate order attributes against packing policy conditions from retrieved skills
2. Apply default logic from multi-select-gb02-r18 for non-member, non-first-order customers
3. Exclude ribbon/cushioning items since gift_wrap and courier are false
4. Seal box with exactly one unit of required items

## Retrieved Lessons
- pack-decorative-ribbon-and-cushioning-pad: Conditional packing based on gift_wrap and courier flags (not needed here)
- multi-select-gb02-r18: Handling of exact unit counts and sealing protocol for non-member, non-first-order customers

## Execution Checklist
1. Confirm order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
2. Pack one unit of `a` (Tea) and `b` (Cookies) based on multi-select-gb02-r18 logic for non-member, non-first-order customers
3. Do not pack items c, d, e, f, x, y as they are not required under current conditions
4. Seal the box when exactly two items (a and b) are present with no extras

## Cautions
- No active flags may indicate no required items, but retrieved skills show a and b are required for non-member, non-first-order customers
- Avoid assuming default items when policy isn't explicitly defined
- Verify that no other items are included in the final box

Current observations and environment feedback always override this skill.