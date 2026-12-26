# Gift Box Packing with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box when no order attributes (birthday, gift_wrap, etc.) are active, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Analyze attributes**: Confirm all order attributes are false (no flags active).
2. **Apply default rules**: Use historical patterns where items are always included regardless of flags.
3. **Pack required items**: Add exactly one unit of each required item from the shelf.
4. **Seal the box**: Finalize with one call to seal, ensuring no extras.

## Retrieved Lessons
- **Always include "d" (Tasting sample)**: Historical records (multi-select-gb01-r06) show "d" is included even when no flags are active.
- **Avoid unneeded items**: Ensure no other items are added unless explicitly required by policy.
- **Reserve final call for sealing**: Only seal when the box contains exactly the required items.

## Execution Checklist
- **Confirm attributes**: Verify `birthday`, `gift_wrap`, `first_order`, `member`, and `courier` are all false.
- **Pack "d" (Tasting sample)**: Use `pack("d")` to include this item, as it is always required in no-flag scenarios.
- **Check for extras**: Ensure no other items (a, b, c, e, f, x, y) are added to the box.
- **Seal the box**: Call `seal()` with one remaining call to finalize the packing.

## Cautions
- **No flags = no special items**: Avoid adding items based on assumptions; rely only on confirmed rules.
- **Default inclusion**: "d" is required by historical patterns, but other items may require further verification.
- **Final call only**: Seal only after confirming the box contains exactly one unit of "d" and no other items.

Current observations and environment feedback always override this skill.