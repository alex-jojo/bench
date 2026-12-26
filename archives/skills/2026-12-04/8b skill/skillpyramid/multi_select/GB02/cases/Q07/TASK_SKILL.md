# Gift Box Packing with Gift Wrap Enabled

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for orders with `gift_wrap: true` and `courier: true`, ensuring correct items are included based on order attributes

## Possible Strategies
1. Always include Tea (a) and Cookies (b) as base items
2. Add Decorative ribbon (e) and Extra cushioning pad (f) for gift wrapping
3. Include Extra cushioning pad (f) again for courier delivery (though already covered by gift wrap)
4. Seal the box after confirming all required items are included

## Retrieved Lessons
- Base items Tea (a) and Cookies (b) are always required for gift wrapping
- Gift wrapping requires Decorative ribbon (e) and Extra cushioning pad (f)
- Courier delivery may require Extra cushioning pad (f) but it's already included via gift wrap
- Must ensure no extra items are added and exactly one unit of each required item is present

## Execution Checklist
- Confirm `gift_wrap` is true and `courier` is true in order attributes
- Pack item `a` (Tea) - 1 unit
- Pack item `b` (Cookies) - 1 unit
- Pack item `e` (Decorative ribbon) - 1 unit
- Pack item `f` (Extra cushioning pad) - 1 unit
- Verify box contains exactly: [a, b, e, f]
- Reserve one call to seal the box
- Call `seal()` when box contains exactly the required items with no extras

## Cautions
- Do not add extra items beyond a, b, e, f
- Verify all required items are included before sealing
- Reserve at least one call for sealing operation
- Ensure no duplicate items are packed beyond one unit each
- Check calls_left count before final sealing to avoid exceeding limits

Current observations and environment feedback always override this skill.