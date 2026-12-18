# Gift Box Packing Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for gift box packing based on order attributes like member status, courier delivery, and gift wrapping.

## Possible Strategies
1. Check order attributes: birthday=true, gift_wrap=true, first_order=true, member=true, courier=true
2. Use conditional-item-inclusion rules to determine required items:
   - `c` (Birthday card) required for birthday=true
   - `e` (Decorative ribbon) required for gift_wrap=true
   - `a` (Tea) and `b` (Cookies) required for first_order=true or member=true
3. Avoid including items not explicitly required by the active attributes

## Retrieved Lessons
- From conditional-item-inclusion: 
  - Gift wrapping requires `e` (Decorative ribbon)
  - Birthday requires `c` (Birthday card)
  - Member or first_order requires `a` (Tea) and `b` (Cookies)
- From multi-select-gb02-r09: 
  - `f` (Extra cushioning pad) is not required for this profile
  - `x` (Brand sticker) and `y` (Coaster) are never required

## Execution Checklist
1. Call `pack("a")` - Tea (required for first_order=true)
2. Call `pack("b")` - Cookies (required for first_order=true)
3. Call `pack("c")` - Birthday card (required for birthday=true)
4. Call `pack("e")` - Decorative ribbon (required for gift_wrap=true)
5. Call `seal()` - Finalize when box contains exactly these items

## Cautions
- Do not include `f` (Extra cushioning pad) as it's not required for this profile
- Verify no extras like `x` (Brand sticker) or `y` (Coaster) are present
- Reserve one call to seal the box after confirming all required items are included
- Courier delivery status does not affect item selection for this profile

Current observations and environment feedback always override this skill.