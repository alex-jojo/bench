# Gift Box Packing Verification for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for orders with `gift_wrap: true` and `member: true`, ensuring compliance with store policies and shelf availability.

## Possible Strategies
1. Confirm `gift_wrap: true` and `member: true` attributes
2. Always include Tea (a) and Cookies (b) as base items
3. Add Decorative ribbon (e) for gift wrapping
4. Add Brand sticker (x) for member status
5. Verify no other items are included

## Retrieved Lessons
- Always include Tea (a) and Cookies (b) as base items (from multi-select-gb02-r09)
- Add Decorative ribbon (e) when `gift_wrap: true` (from multi-select-gb02-r06)
- Add Brand sticker (x) when `member: true` (from multi-select-gb02-r04)
- Avoid extra items beyond required components (from multi-select-gb02-r16)

## Execution Checklist
- Confirm `gift_wrap: true` and `member: true` in order attributes
- Pack `a` (Tea) - First required item
- Pack `b` (Cookies) - Second required item
- Pack `e` (Decorative ribbon) - For gift wrapping
- Pack `x` (Brand sticker) - For member status
- Reserve one call to seal the box
- Verify box contains exactly: [a, b, e, x]
- Call seal() when all required items are included

## Cautions
- Do not add extra cushioning (f) or birthday card (c) when not required
- Ensure no items are omitted from required list
- Verify shelf inventory contains all required items
- Complete within 12 calls including sealing
- Avoid combining with skills that conditionally add a or b

Current observations and environment feedback always override this skill.