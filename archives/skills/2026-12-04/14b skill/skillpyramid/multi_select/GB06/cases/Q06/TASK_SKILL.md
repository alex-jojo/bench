# Gift Box Condition Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for gift box packing based on order attributes (member, gift_wrap, etc.) using the store's fixed packing policy.

## Possible Strategies
Evaluate each shelf item against the order's attributes using conditional logic derived from retrieved skills. Pack exactly one unit of each required item and seal the box when all requirements are met.

## Retrieved Lessons
- multi-select-gb06-r19: Conditional logic for gift box packing with member/gift_wrap profiles
- multi-select-gb06-r15: Handling member-specific item requirements and sealing procedures
- multi-select-gb06-r08: Exactly-one-unit packing constraints for required items

## Execution Checklist
1. Parse order attributes: member=true, gift_wrap=true, birthday=false, first_order=false, courier=false
2. Evaluate each shelf item against conditional rules:
   - Include `e` (Decorative ribbon) if `gift_wrap` is true
   - Exclude `c` (Birthday card) as `birthday` is false
   - Exclude `f` (Extra cushioning pad) as `courier` is false
   - Exclude `a` (Tea) and `b` (Cookies) as `first_order` is false
   - No explicit rules for `x` (Brand sticker) or `y` (Coaster) based on current attributes
3. Pack `e` (Decorative ribbon) using `pack("e")`
4. Seal the box with `seal()` after confirming only required items are present

## Cautions
- Strictly adhere to the "exactly one unit" rule for required items
- Avoid adding items not explicitly required by the policy (e.g., `d`, `x`, `y`)
- Ensure all required items are included based on current order attributes
- Member status may influence other rules not explicitly covered in this scenario

Current observations and environment feedback always override this skill.