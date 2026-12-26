# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for gift wrapping and membership profiles, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. Use gift_wrap and member attributes to determine required items
2. Pack exactly one unit of each required item
3. Seal the box when all required items are included and no extras exist

## Retrieved Lessons
- From conditional-item-inclusion: 
  - gift_wrap=true → pack e (Decorative ribbon), x (Brand sticker)
  - member=true → pack b (Cookies), a (Tea)
- From multi-select-gb11-r12: 
  - first_order=false → no additional tea requirement
  - member=true → include a (Tea) and b (Cookies)
- From multi-select-gb11-r03: 
  - member=true → exclude y (Coaster) and x (Brand sticker) when gift_wrap=false
  - but gift_wrap=true here, so x is included

## Execution Checklist
1. **Check order attributes**: gift_wrap=true, member=true, first_order=false, courier=false
2. **Pack required items**:
   - pack("e") for gift_wrap
   - pack("x") for gift_wrap
   - pack("b") for member
   - pack("a") for member
3. **Verify exclusions**:
   - Ensure y (Coaster) is not packed
   - Confirm no extra units of required items
4. **Seal the box** when all required items are included and no extras exist

## Cautions
- Assumes no conflicting attribute interactions (e.g., member and courier)
- Verify items are included exactly once
- Do not pack items not specified in the required list
- Reserve one call to seal the box

Current observations and environment feedback always override this skill.