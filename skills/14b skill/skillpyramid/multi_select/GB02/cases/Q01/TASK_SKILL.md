# Gift Box Packing for First Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a customer's first purchase, ensuring exactly one unit of required items and no extraneous items.

## Possible Strategies
Based on historical data, first_order triggers inclusion of Tea (a) and Cookies (b). Other items like Brand sticker (x) and Coaster (y) are explicitly excluded. Courier delivery (f) is not required here since courier is false.

## Retrieved Lessons
- From multi-select-gb02-r10: Tea (a) and Cookies (b) are required for first_order, while Coaster (y) is never required.
- From multi-select-gb02-r06: Tea (a), Cookies (b), and Extra cushioning pad (f) earned rewards when packed, but f is only needed for courier delivery.
- From multi-select-gb02-r15: Including unneeded items like Birthday card (c) or Tasting sample (d) causes failure when they are not conditionally required.

## Execution Checklist
1. Confirm first_order is true (current profile).
2. Pack exactly one unit of Tea (a) and Cookies (b).
3. Do not pack any other items (e.g., x, y, c, d, f).
4. Seal the box only when it contains exactly a and b with no other items.

## Cautions
- Never assume item requirements based on names (e.g., "Birthday card" is not required here despite the name).
- Verify no extra items are packed, as even one unneeded item (like y) causes task failure.
- Courier-related items (f) are irrelevant here since courier is false.

Current observations and environment feedback always override this skill.