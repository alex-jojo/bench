# Gift Box Packing for Gift-Wrap Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items required by the gift-wrap profile and seal the box with exactly one unit of each required item.

## Possible Strategies
Determine required items based on the gift_wrap attribute being true, pack each once, verify no extra items, and seal the box.

## Retrieved Lessons
- **multi-select-gb12-r07**: Birthday card inclusion logic (though not directly applicable here, it highlights conditional item inclusion).
- **multi-select-gb12-r03**: Exact unit packing and verification of required items.
- **multi-select-gb12-r05**: Gift-wrap item selection based on profile-specific requirements.

## Execution Checklist
1. Identify items required by the gift_wrap attribute (e.g., Decorative ribbon `e`, Brand sticker `x`).
2. Pack one unit of each required item using `pack(item)`.
3. Verify the box contains no extraneous items.
4. Call `seal()` when all required items are packed exactly once.

## Cautions
- Avoid adding items not required by the current order attributes (e.g., `a`, `b`, `d`, `f` unless explicitly needed).
- Ensure exactly one unit of each required item is present.
- Confirm gift-wrap-specific requirements are fully met.

Current observations and environment feedback always override this skill.