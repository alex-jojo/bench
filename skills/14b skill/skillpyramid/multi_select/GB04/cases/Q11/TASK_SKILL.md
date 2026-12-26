# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift-box packing for a store order with specific attributes: courier delivery, gift wrapping, and store membership.

## Possible Strategies
Determine required items based on:
1. `gift_wrap` = true → include e (Decorative ribbon)
2. `courier` = true → include f (Extra cushioning pad)
3. `member` = true and `first_order` = false → include a (Tea) and b (Cookies)
4. Exclude all other items (c, d, x, y) based on historical failures

## Retrieved Lessons
- From **multi-select-gb04-r02**: a and b are required when member is true and first_order is false
- From **multi-select-gb04-r04**: f is required when courier is true
- From **multi-select-gb04-r14**: e is required when gift_wrap is true
- From **multi-select-gb04-r10**: d (Tasting sample) was excluded in similar profiles

## Execution Checklist
1. Confirm order attributes: member=true, first_order=false, gift_wrap=true, courier=true
2. Pack a (Tea) and b (Cookies) based on member=true and first_order=false
3. Pack e (Decorative ribbon) based on gift_wrap=true
4. Pack f (Extra cushioning pad) based on courier=true
5. Ensure no other items (c, d, x, y) are packed
6. Call seal() only when exactly one unit of a, b, e, f are in the box

## Cautions
- Do not assume items are required based on name matching (e.g., "Birthday card" for non-birthday orders)
- Avoid including untested items (c, d, x, y) based on historical failures
- Double-check that all required items are packed exactly once before sealing

Current observations and environment feedback always override this skill.