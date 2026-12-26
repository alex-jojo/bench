# Gift Box Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs exactly one unit of each required shelf item for gift wrapping orders, considering member status and delivery type.

## Possible Strategies
1. Always include Tea (a) and Cookies (b) as base items for gift wrapping
2. Add Decorative ribbon (e) for gift wrapping
3. Add Extra cushioning pad (f) for courier delivery
4. Add Brand sticker (x) for store members
5. Seal the box after confirming all required items are included

## Retrieved Lessons
- Tea (a) and Cookies (b) are always required for gift wrapping (from multi-select-gb02-r09 and r17)
- Decorative ribbon (e) is required when gift_wrap is true (from multi-select-gb02-r09)
- Extra cushioning pad (f) is required for courier delivery (from multi-select-gb02-r06)
- Brand sticker (x) is required for store members (from multi-select-gb02-r06)

## Execution Checklist
1. Confirm order attributes: gift_wrap=true, member=true, courier=true
2. Pack "a" (Tea) - 1 unit
3. Pack "b" (Cookies) - 1 unit
4. Pack "e" (Decorative ribbon) - 1 unit
5. Pack "f" (Extra cushioning pad) - 1 unit
6. Pack "x" (Brand sticker) - 1 unit
7. Call seal() when box contains exactly: ["a", "b", "e", "f", "x"]

## Cautions
- Ensure no extra items are added beyond required components
- Verify all required items are present before sealing
- Member status triggers brand sticker inclusion
- Courier delivery requires extra cushioning pad
Current observations and environment feedback always override this skill.