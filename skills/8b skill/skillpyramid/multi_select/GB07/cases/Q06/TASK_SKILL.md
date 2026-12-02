# Gift Box Packing by Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift box based on order attributes and seal the box.

## Possible Strategies
1. Identify required items based on gift_wrap and member status
2. Pack exactly one unit of each required item
3. Seal the box with no extra items

## Retrieved Lessons
- **Item a (Tea)**: Required if `member` is true (confirmed by multiple skills)
- **Item b (Cookies)**: Required if `member` is true (confirmed by multiple skills)
- **Item e (Decorative ribbon)**: Required if `gift_wrap` is true (confirmed by multiple skills)
- **Items c, d, f, x, y**: Not required for current attributes (birthday=false, courier=false)

## Execution Checklist
- **Check order attributes**: `member` is true, `gift_wrap` is true
- **Pack item a (Tea)**: Required for member status
- **Pack item b (Cookies)**: Required for member status
- **Pack item e (Decorative ribbon)**: Required for gift wrapping
- **Verify box contents**: Ensure exactly [a, b, e] with no extras
- **Call seal()**: Only when box contains exactly the required items

## Cautions
- Avoid adding items not required by attributes
- Ensure no duplicates or missing required items
- Reserve final seal call for exact match verification
- Do not include items d, f, x, y as they are not required for this profile

Current observations and environment feedback always override this skill.