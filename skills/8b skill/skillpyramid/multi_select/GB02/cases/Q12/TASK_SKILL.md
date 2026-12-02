# Gift Box Packing with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for gift wrapping orders, following store policies for required items.

## Possible Strategies
1. Confirm `gift_wrap: true` in order attributes
2. Pack mandatory items: Tea (a) and Cookies (b) using shared operation
3. Add conditional items: Decorative ribbon (e) and Extra cushioning pad (f) due to `gift_wrap: true`
4. Seal box after confirming exactly these items

## Retrieved Lessons
- Always include Tea (a) and Cookies (b) for gift wrapping (from multi-select-gb02-r20, r09, r17)
- Add Decorative ribbon (e) and Extra cushioning pad (f) when `gift_wrap` is true (from multi-select-gb02-r20, r09, r16)
- Avoid adding extra items not specified in policies
- Must execute within 12-call limit

## Execution Checklist
- Verify `gift_wrap` is true in order attributes
- Pack `a` (Tea) - 1 unit
- Pack `b` (Cookies) - 1 unit
- Pack `e` (Decorative ribbon) - 1 unit
- Pack `f` (Extra cushioning pad) - 1 unit
- Confirm box contains exactly: [a, b, e, f]
- Call seal() when box contains exactly these items (no extras, no omissions)

## Cautions
- Do not add items beyond a, b, e, f
- Ensure no duplicate packs of these items
- Reserve one call for sealing
- Verify all required items are included before sealing
- This policy assumes no other active attributes (birthday, member, etc.) are modifying requirements

Current observations and environment feedback always override this skill.