# Gift Box Policy Implementation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift box packing based on order attributes (birthday, first_order, gift_wrap)

## Possible Strategies
1. Evaluate each shelf item against the current order attributes (birthday=true, first_order=true, gift_wrap=true)
2. Apply attribute-based inclusion rules derived from historical episodes
3. Pack exactly one unit of each required item
4. Seal the box only when all required items are included and no extraneous items are present

## Retrieved Lessons
- **multi-select-gb05-r15**: Confirms a (Tea) and b (Cookies) are required when first_order is true. Excludes x (Brand sticker) when gift_wrap is true.
- **multi-select-gb05-r12**: Indicates c (Birthday card) is required when birthday is true.
- **multi-select-gb05-r08**: Shows e (Decorative ribbon) is included when gift_wrap is true.
- **multi-select-gb05-r10**: Reinforces that a (Tea) and b (Cookies) are always required regardless of other attributes.

## Execution Checklist
1. Parse current order attributes: birthday=true, first_order=true, gift_wrap=true
2. Determine required items:
   - a (Tea): Required by first_order=true (r15) and always required (r10)
   - b (Cookies): Required by first_order=true (r15) and always required (r10)
   - c (Birthday card): Required by birthday=true (r12)
   - e (Decorative ribbon): Required by gift_wrap=true (r08)
   - Exclude d (Tasting sample): Not required (courier=false, r15)
   - Exclude f (Extra cushioning pad): Not required (courier=false, r10)
   - Exclude x (Brand sticker): Excluded by gift_wrap=true (r15)
   - Exclude y (Coaster): No evidence of requirement
3. Pack each required item once using `pack(item)`
4. Seal the box using `seal()` only when exactly one unit of a, b, c, and e are present

## Cautions
- Do not assume item necessity based on item name alone (e.g., "Birthday card" is only required when birthday=true)
- Verify attribute combinations for edge cases (e.g., birthday=true + first_order=true)
- Ensure no duplicate items in final box (each required item must be packed exactly once)
- Do not include items with no evidence of requirement (d, f, x, y)

Current observations and environment feedback always override this skill.