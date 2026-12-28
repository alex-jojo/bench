# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal the gift box with exactly one unit of each required item based on order attributes.

## Possible Strategies
Evaluate each shelf item against the order attributes to determine if it is required. Pack one unit of each required item and seal the box when complete.

## Retrieved Lessons
- **multi-select-gb10-r18**: Items are required based on specific attributes (e.g., `first_order`, `gift_wrap`, `member`, `courier`).
- **multi-select-gb10-r15**: Items are required if multiple attributes are true (e.g., `first_order` and `member`).
- **multi-select-gb10-r09**: Items are required if specific attributes are true (e.g., `birthday`).

## Execution Checklist
1. **Check order attributes**: 
   - `birthday`: false → no items related to birthday (c).
   - `member`: false → no items related to member (x).
   - `first_order`: false → no items related to first_order (a, b, d).
   - `gift_wrap`: false → no items related to gift_wrap (e, f).
   - `courier`: false → no items related to courier (y).

2. **Determine required items**: 
   - None of the items are required based on the current attributes.

3. **Pack items**: 
   - No items to pack (box is empty).

4. **Seal the box**: 
   - Call `seal()` when the box contains exactly one unit of each required item (none in this case).

## Cautions
- Assumes fixed policy; may require adjustments if attributes influence multiple items.
- Current order attributes result in no required items, so the box remains empty.
- Sealing the empty box is the correct action per the task instructions.