# Gift Box Packing for First-Time Member Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time store members (first_order=true, member=true) without birthday, gift_wrap, or courier requirements, following fixed policy rules.

## Possible Strategies
1. Use core-packing-rules for attribute-based inclusions (c, e, f) but none apply here
2. Apply profile-specific rules for member=true (require a, b)
3. Seal only when exactly one unit of required items is present

## Retrieved Lessons
- From multi-select-gb01-r15: Core rules for c, e, f are not needed when birthday/gift_wrap/courier are false
- From multi-select-gb01-r20: First-order handling requires a and b when courier is true, but this applies to member=true regardless of courier
- From multi-select-gb01-r03: Member=true triggers a and b inclusion regardless of other attributes

## Execution Checklist
1. Confirm order attributes: first_order=true, member=true, birthday=false, gift_wrap=false, courier=false
2. Pack **a (Tea)** and **b (Cookies)** exactly once (required by member=true)
3. Do not pack c, e, f (none required by current attributes)
4. Do not pack x, y (not mentioned in any rules)
5. Call seal() when box contains exactly [a, b]

## Cautions
- Must strictly follow policy rules to avoid incorrect items
- Sealing must occur only when all requirements are met (exactly a and b)
- Do not add extra copies of any items
- Courier=false means f (Extra cushioning pad) is not required

Current observations and environment feedback always override this skill.