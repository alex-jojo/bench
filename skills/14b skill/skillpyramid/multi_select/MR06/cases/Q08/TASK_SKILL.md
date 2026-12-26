# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device enablement for large meetings (large_meeting = true) with no breakout groups or other attributes, following the venue's fixed setup policy.

## Possible Strategies
Use the device-enablement-attributes rules to determine required devices based on booking attributes. For large_meeting = true with all other attributes false, enable main lighting (a) and door occupancy sign (b).

## Retrieved Lessons
- **device-enablement-attributes**: Core logic for device selection based on booking attributes. Enables a and b when large_meeting = true.
- **multi-select-mr06-r19**: Context for breakout group handling (not needed here as breakout_groups = false).
- **multi-select-mr06-r18**: Training session device rules (not applicable here as training = false).

## Execution Checklist
1. Confirm booking attributes: large_meeting = true, remote_attendees = false, presentation = false, breakout_groups = false, training = false.
2. Enable device `a` (Main lighting) using enable_device('a').
3. Enable device `b` (Door occupancy sign) using enable_device('b').
4. Verify the on-list contains exactly ['a', 'b'] with no extra devices.
5. Confirm room readiness with ready() call.

## Cautions
- Do not assume device requirements based on name matches alone (e.g., "lighting" might refer to decorative lights x, but policy specifies main lighting a for large meetings).
- Verify all attributes even if not explicitly mentioned in the request.
- Breakout_groups = false means no shared whiteboard link (f) is required.
- Repeating enable calls or invalid devices consumes turns without reward.

Current observations and environment feedback always override this skill.