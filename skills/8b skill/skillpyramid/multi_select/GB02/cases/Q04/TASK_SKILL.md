# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items for gift boxing using fixed packing rules, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. Always pack Tea (a) and Cookies (b) as base items
2. Add Coaster (y) for first_order true
3. Add Brand sticker (x) for member true
4. Seal box after confirming all required items

## Retrieved Lessons
- Base items Tea (a) and Cookies (b) are always required (from multi-select-gb02-r04, r06, r17)
- First_order true requires Coaster (y) (from multi-select-gb02-r06)
- Member true requires Brand sticker (x) (from multi-select-gb02-r06)

## Execution Checklist
- Confirm order attributes: first_order=true, member=true
- Pack Tea (a) - 1 unit
- Pack Cookies (b) - 1 unit
- Pack Coaster (y) - 1 unit (for first_order)
- Pack Brand sticker (x) - 1 unit (for member)
- Call seal() when box contains exactly [a, b, y, x]

## Cautions
- Assumes base items Tea (a) and Cookies (b) are always required
- Requires 4 pack calls and 1 seal call (total 5 calls)
- No other items should be included
- Current observation shows gift_wrap=false, birthday=false, courier=false so no additional items required

Current observations and environment feedback always override this skill.