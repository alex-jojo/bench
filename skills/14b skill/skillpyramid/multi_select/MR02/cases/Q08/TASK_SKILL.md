# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large meeting using attribute-based rules and historical patterns from similar setups.

## Possible Strategies
Evaluate each device against the large_meeting attribute and any intersecting attributes from the booking profile, using historical patterns from similar setups.

## Retrieved Lessons
- **multi-select-mr02-r16**: Attribute-based device selection for large meetings shows that when `large_meeting` is true, devices a (Main lighting) and b (Door occupancy sign) are typically enabled.
- **multi-select-mr02-r07**: Room setup with attribute delegation suggests using shared rules for device enablement based on meeting attributes.
- **multi-select-mr02-r09**: Training session logic for large groups indicates that main lighting (a) and door occupancy sign (b) are required for large meetings, even without training.

## Execution Checklist
1. Check if `large_meeting` is true (it is).
2. Enable device a (Main lighting) as it is required for large meetings.
3. Enable device b (Door occupancy sign) as it is required for large meetings.
4. Confirm no other attributes (presentation, remote_attendees, training, breakout_groups) are true, so no additional devices are needed.
5. Call `ready()` to confirm the room is ready with devices a and b enabled.

## Cautions
- Do not assume device requirements based on names alone.
- Must strictly follow the fixed setup policy even if it contradicts intuitive expectations.
- Verify all decisions against the provided reference material if available.

Current observations and environment feedback always override this skill.