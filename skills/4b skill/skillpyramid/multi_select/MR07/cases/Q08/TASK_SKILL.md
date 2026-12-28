# Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable room devices for a large meeting based on booking attributes and venue policy, ensuring only required devices are active.

## Possible Strategies
- Identify devices required by the "large_meeting" attribute and fixed venue policy.
- Enable devices one by one according to the policy, then confirm room readiness.

## Retrieved Lessons
- Always require main lighting (a) for any meeting.
- Enable shared whiteboard link (f) if breakout_groups is true, but it is false here.
- Fixed setup devices (e.g., b) are enabled by default if untested, but not required here.

## Execution Checklist
1. Enable main lighting (a) as it is always required for meetings.
2. Verify no other devices are needed based on attributes (presentation, training, remote_attendees, breakout_groups).
3. Call `ready()` after enabling the correct devices.

## Cautions
- Assume venue policy overrides attribute-based assumptions.
- Verify device requirements against the catalog and policy.
- Do not enable devices without clear policy justification.