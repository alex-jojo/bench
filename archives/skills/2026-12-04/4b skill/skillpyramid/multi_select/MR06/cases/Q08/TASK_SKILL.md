# Device Configuration for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting based on booking attributes (large_meeting: true, breakout_groups: false) and current device states.

## Possible Strategies
1. Identify devices required for large_meeting (e, f) based on policy and booking attributes.
2. Turn off devices not required by the booking attributes (c, y).
3. Confirm readiness by ensuring required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Use attributes to determine device states (e.g., large_meeting requires e and f).
- **multi-select-mr06-r13**: When breakout_groups is true, e and f are on. Though breakout_groups is false here, large_meeting requires e and f.

## Execution Checklist
1. Check current on-list: c, e, f, y.
2. Turn off device c (initially on, not required for large_meeting).
3. Turn off device y (initially on, not required for large_meeting).
4. Confirm devices e and f are on.
5. Call `ready()` to confirm the room is ready.

## Cautions
- Assumes large_meeting is the primary driver; ignores breakout_groups (false) and other attributes unless they overlap with large_meeting requirements.
- Ensure no other devices are left on beyond those required by the booking attributes.
- If all switches start correct, the room can succeed with zero process points.