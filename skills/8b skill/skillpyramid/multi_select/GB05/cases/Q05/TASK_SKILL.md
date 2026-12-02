# Gift Box Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes when gift wrapping is requested, then pack and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes: `gift_wrap=true`, `birthday=false`, `member=false`, `first_order=false`, `courier=false`
2. Apply conditional item inclusion rules from historical packing policies
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included

## Retrieved Lessons
- **Gift Wrap Requirement**: When `gift_wrap` is true, `e` (Decorative ribbon) is required (confirmed in R01)
- **Member Exclusion**: `x` (Brand sticker) is only added when `member` is true (not applicable here)
- **Birthday Exclusion**: `c` (Birthday card) and `e` (Decorative ribbon) are excluded when `birthday` is false (confirmed in R07)
- **Courier Exclusion**: `f` (Extra cushioning pad) is only required when `courier` is true (not applicable here)
- **First Order Exclusion**: `d` (Tasting sample) is only required when `first_order` is true (not applicable here)

## Execution Checklist
1. **Check order attributes**: Confirm `gift_wrap=true` and other attributes
2. **Pack required items**: 
   - `e` (Decorative ribbon) - Required for gift wrapping (R01)
   - `x` (Brand sticker) - Not required (member=false)
   - `c` (Birthday card) - Excluded (birthday=false)
   - `f` (Extra cushioning pad) - Excluded (courier=false)
   - `d` (Tasting sample) - Excluded (first_order=false)
   - `y` (Coaster) - Excluded (gift_wrap=true, confirmed in R01)
   - `a` (Tea) - Not required
   - `b` (Cookies) - Not required
3. **Seal the box**: Ensure exactly `e` is included with no extras

## Cautions
- Avoid adding items not specified in packing policies
- Reserve final seal call for validation
- Verify item requirements against all applicable attributes
- Do not include `y` (Coaster) when `gift_wrap` is true
- Confirm no unneeded items are included
Current observations and environment feedback always override this skill.