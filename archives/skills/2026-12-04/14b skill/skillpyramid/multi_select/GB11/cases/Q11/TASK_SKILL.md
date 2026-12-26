# Gift Box Packing for Member, Courier, and Gift Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for non-birthday orders where the customer is a member, courier delivery is requested, and gift wrap is enabled. Ensure exactly one unit of each required item is included.

## Possible Strategies
1. Use standard non-birthday items (Tea, Cookies, Tasting sample) triggered by member or courier status.
2. Add Decorative ribbon for gift wrap requirement.
3. Include Extra cushioning pad for courier delivery.
4. Exclude unneeded items like Birthday card, Brand sticker, and Coaster.

## Retrieved Lessons
- Standard non-birthday gift boxes include items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when member, courier, or first_order attributes are true.
- Gift wrap (`gift_wrap: true`) requires `e` (Decorative ribbon).
- Courier delivery (`courier: true`) requires `f` (Extra cushioning pad).
- Brand stickers (`x`) are excluded even when member: true.

## Execution Checklist
1. Confirm order attributes: birthday=false, member=true, courier=true, gift_wrap=true.
2. Pack exactly one unit each of:
   - `a` (Tea) - Required by member/courier status
   - `b` (Cookies) - Required by member/courier status
   - `d` (Tasting sample) - Required by member/courier status
   - `e` (Decorative ribbon) - Required by gift_wrap=true
   - `f` (Extra cushioning pad) - Required by courier=true
3. Verify no unneeded items are included:
   - Exclude `c` (Birthday card) - birthday=false
   - Exclude `x` (Brand sticker) - not required for this profile
   - Exclude `y` (Coaster) - no evidence of requirement
4. Seal the box only when all required items are present with exactly one unit each.

## Cautions
- Never include `c` (Birthday card) for non-birthday orders.
- Avoid adding `x` (Brand sticker) even with member: true.
- Courier delivery always requires `f` (Extra cushioning pad).
- Gift wrap requires `e` (Decorative ribbon) but does not affect other item requirements.
- Ensure no extra copies of required items are added.

Current observations and environment feedback always override this skill.