# Gift Box Packing Policy (Conditional)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items based on customer profile attributes (birthday, member, first_order) using conditional logic derived from historical patterns and reference material.

## Possible Strategies
1. Use conditional inclusion rules from retrieved skills for profile-specific items
2. Apply explicit exclusion rules for items not required by current attributes
3. Verify exact one-unit inclusion of required items before sealing

## Retrieved Lessons
- multi-select-gb03-r20: When member and first_order are true, include items a (Tea), b (Cookies), and d (Tasting sample)
- multi-select-gb03-r09: When birthday is true, include c (Birthday card) via conditional logic
- multi-select-gb03-r12: Exclude items not explicitly required by profile attributes

## Execution Checklist
1. Confirm current order attributes: birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. Pack items based on conditional rules:
   - Include a (Tea), b (Cookies), d (Tasting sample) due to member=true and first_order=true
   - Include c (Birthday card) due to birthday=true
   - Exclude e (Decorative ribbon) as gift_wrap=false
   - Exclude f (Extra cushioning pad) as courier=false
   - Exclude x (Brand sticker), y (Coaster), and other items not specified by conditions
3. Ensure exactly one unit of each required item (a, b, c, d) is packed
4. Seal the box only when all required items are present and no unneeded items are included

## Cautions
- Do not assume item requirements based on names alone (e.g., "Birthday card" is only included when birthday=true)
- Strictly follow conditional logic derived from profile attributes and reference material
- Verify exclusion of items not explicitly required by current conditions
- Avoid including items like y (Coaster) which resulted in 0 reward in historical attempts

Current observations and environment feedback always override this skill.