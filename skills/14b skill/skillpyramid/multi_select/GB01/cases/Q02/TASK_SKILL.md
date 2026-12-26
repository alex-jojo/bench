# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on order attributes (birthday, first_order, etc.), then seal it.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes (birthday: true, first_order: true) using conditional logic.
2. Pack required items once each, avoiding duplicates.
3. Seal the box only when all required items are included with no extras.

## Retrieved Lessons
- **conditional-item-inclusion**: Items are conditionally included based on attributes like birthday and first_order, not just their names.
- **multi-select-gb01-r12**: Birthday orders may require a "Birthday card" (c), and first_orders might include a "Tasting sample" (d) or "Coaster" (y) if member: true.
- **multi-select-gb01-r13**: Verify that items are required by exactly two attributes (e.g., birthday + first_order) if applicable.

## Execution Checklist
1. Check if "Birthday card" (c) is required (birthday: true) ✅ Yes.
2. Check if "Tea" (a) and "Cookies" (b) are required (first_order: true + member: true) ❌ No (member: false).
3. Check if "Tasting sample" (d) is required (gift_wrap: true) ❌ No.
4. Pack item c (Birthday card) using `pack("c")`.
5. Seal the box with `seal()` only when all required items are included and no extras exist.

## Cautions
- Never add items based on assumptions about their names (e.g., "Birthday card" might not be required if policy rules change).
- Avoid packing extra copies of any item.
- Do not seal until all required items are confirmed present.

Current observations and environment feedback always override this skill.