# Gift Box Packing Logic for Birthday, Courier, and Member Profiles

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and pack exactly one unit of each required shelf item for orders with birthday, courier, and member attributes, following the store's fixed packing policy.

## Possible Strategies
1. Always include Tea (a) and Cookies (b) as base items
2. Add Birthday card (c) when birthday is true
3. Add Extra cushioning pad (f) for courier delivery
4. Add Brand sticker (x) for store members
5. Seal the box after confirming all required items are included

## Retrieved Lessons
- Tea (a) and Cookies (b) are always required (from multi-select-gb02-r09)
- Birthday card (c) is required when birthday is true (from multi-select-gb02-r17)
- Extra cushioning pad (f) is required for courier delivery (from multi-select-gb02-r06)
- Brand sticker (x) is required for store members (from multi-select-gb02-r06)

## Execution Checklist
- [ ] Pack "a" (Tea) - Always required
- [ ] Pack "b" (Cookies) - Always required
- [ ] Pack "c" (Birthday card) - Required when birthday is true
- [ ] Pack "f" (Extra cushioning pad) - Required when courier is true
- [ ] Pack "x" (Brand sticker) - Required when member is true
- [ ] Seal() - Only after confirming exactly the required items are present

## Cautions
- Ensure no extra items are added beyond the required list
- Verify attribute conditions match the current order profile
- Reserve one call for sealing (total 5 pack calls + 1 seal = 6 calls)
- Do not include items like "e" (ribbon) or "y" (coaster) as they are not required with gift_wrap: false

Current observations and environment feedback always override this skill.