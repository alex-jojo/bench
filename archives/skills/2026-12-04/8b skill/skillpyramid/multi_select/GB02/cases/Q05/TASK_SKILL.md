# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift wrapping based on order attributes, pack exactly one unit of each required item, and seal the box when requirements are met.

## Possible Strategies
1. Use the always-pack-tea-and-cookies skill to include mandatory items (a, b)
2. Check order attributes to determine conditional requirements
3. Pack exactly one unit of each required item
4. Seal the box only when it contains exactly the required items

## Retrieved Lessons
- Tea (a) and Cookies (b) are always required (from multi-select-gb02-r09, multi-select-gb02-r17)
- Conditional items (e, c, f, x, y) are only required when specific attributes are true (from multi-select-gb02-r04, multi-select-gb02-r06)
- Must verify no unneeded items are included (from multi-select-gb02-r16)

## Execution Checklist
1. Confirm order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
2. Pack "a" (Tea) - always required
3. Pack "b" (Cookies) - always required
4. Verify box contains exactly ["a", "b"] (no extra items)
5. Call seal() when box contains exactly one unit of each required item

## Cautions
- Do not add conditional items when their corresponding attributes are false
- Ensure no additional items are packed beyond the always-required ones
- Reserve one call to seal() after confirming requirements are met
- This policy assumes no active order flags when no attributes are specified

Current observations and environment feedback always override this skill.