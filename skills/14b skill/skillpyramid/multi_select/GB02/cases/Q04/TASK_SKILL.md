# Gift Box Packing for First-Time Members

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack required items for first-time store members (first_order=true, member=true) based on the store's fixed packing policy.

## Possible Strategies
1. Identify items required by first_order and member attributes
2. Pack exactly one unit of each required item
3. Seal the box when all required items are packed

## Retrieved Lessons
- From multi-select-gb02-r13: First-time members (first_order=true, member=true) typically receive Tea (a) and Cookies (b). Additional items like Tasting sample (d) require courier=true which is not present here.
- From multi-select-gb02-r10: First-time orders (first_order=true) always include Tea (a) and Cookies (b). Birthday cards (c) are excluded when birthday=false.
- From multi-select-gb02-r15: Mandatory items for member=true profiles are Tea (a) and Cookies (b). No other items are required when courier=false and gift_wrap=false.

## Execution Checklist
1. Confirm order attributes: first_order=true, member=true, birthday=false, gift_wrap=false, courier=false
2. Pack exactly one unit of Tea (a) and Cookies (b)
3. Verify no other items are needed based on current attributes
4. Seal the box when exactly two items (a and b) are present

## Cautions
- Do not include Birthday card (c) when birthday=false
- Do not add Tasting sample (d) without courier=true
- Do not include decorative ribbon (e) or cushioning pad (f) without gift_wrap=true or courier=true
- Ensure exactly one unit of each required item is included
- Verify no extraneous items are present in the final box

Current observations and environment feedback always override this skill.