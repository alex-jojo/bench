# Gift Wrap Packing Protocol

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items (a, b, f) when gift_wrap is true and seal the box with no additional items.

## Possible Strategies
1. Confirm gift_wrap attribute is true
2. Pack Tea (a), Cookies (b), and Extra cushioning pad (f) exactly once
3. Verify no other items are present before sealing

## Retrieved Lessons
- The pack-a-b-f-for-gift-wrap skill confirms a, b, and f are required for gift_wrap
- Multi-select-gb10-r17 establishes gift wrap policy baseline
- Other skills mention additional items but these are not required for this specific gift_wrap scenario

## Execution Checklist
1. Verify gift_wrap is true (current observation confirms this)
2. Execute pack(a) - adds Tea
3. Execute pack(b) - adds Cookies
4. Execute pack(f) - adds Extra cushioning pad
5. Confirm box contains exactly [a, b, f] (no other items)
6. Call seal() to complete

## Cautions
- Do not add items beyond a, b, f
- Ensure exactly one unit of each item
- Reserve final seal call after all required items are packed
- No other attributes (birthday, member, etc.) affect this configuration

Current observations and environment feedback always override this skill.