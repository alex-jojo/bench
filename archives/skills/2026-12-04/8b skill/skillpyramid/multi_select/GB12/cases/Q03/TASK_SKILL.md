# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items must be included in a gift box based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order) to identify required items
2. Pack exactly one unit of each required item
3. Seal the box after verification

## Retrieved Lessons
- **conditional-item-inclusion-based-on-order-attributes**: 
  - Member = true → include a (Tea), b (Cookies)
  - First_order = true → include d (Tasting sample)
  - Birthday = true → include c (Birthday card)
  - Gift_wrap = false → exclude e (Decorative ribbon)
- **multi-select-gb12-r05**: 
  - Confirms a, b, d are required for first_order = true
  - Confirms c is excluded when gift_wrap = false
- **multi-select-gb12-r08**: 
  - Reinforces that f, x, y are not required for this profile

## Execution Checklist
1. **Verify order attributes**: birthday=true, member=true, first_order=true, gift_wrap=false
2. **Pack required items**:
   - Pack a (Tea) - Required for member=true
   - Pack b (Cookies) - Required for member=true
   - Pack d (Tasting sample) - Required for first_order=true
   - Pack c (Birthday card) - Required for birthday=true
3. **Confirm no extras**: Ensure f, x, y are not included
4. **Seal the box** after all required items are packed (reserving one call for sealing)

## Cautions
- Do not include e (Decorative ribbon) when gift_wrap=false
- Verify all required items are included before sealing
- Reserve one tool call for the seal operation
- This profile does not require f (Extra cushioning pad), x (Brand sticker), or y (Coaster)

Current observations and environment feedback always override this skill.