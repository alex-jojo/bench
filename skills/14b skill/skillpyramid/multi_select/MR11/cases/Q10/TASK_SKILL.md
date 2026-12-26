# Meeting Room Device Setup for Training with Breakout Groups, Large Meetings, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices based on session attributes (remote_attendees, breakout_groups, large_meeting, training) using attribute-specific activation rules.

## Possible Strategies
1. Identify required devices based on session attributes:
   - **remote_attendees = true** → Enable Video Conferencing Terminal (d)
   - **large_meeting = true** → Enable Main Lighting (a) and Door Occupancy Sign (b)
   - **breakout_groups = true** → Enable Shared Whiteboard Link (f)
   - **training = true** → No additional devices required (presentation is false)
2. Enable each required device sequentially.
3. Confirm room readiness with `ready()` call.

## Retrieved Lessons
- **device-configuration-attribute-based**: Confirmed that remote_attendees triggers d, large_meeting triggers a and b, breakout_groups triggers f.
- **multi-select-mr11-r19**: Training sessions with remote attendees and large meetings require a, b, d, but f may be required for breakout groups.
- **multi-select-mr11-r08**: Breakout groups with no remote attendees required f, but this case includes remote attendees, so d is added.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large_meeting (true).
2. **Enable Door Occupancy Sign (b)**: Required for large_meeting (true).
3. **Enable Video Conferencing Terminal (d)**: Required for remote_attendees (true).
4. **Enable Shared Whiteboard Link (f)**: Required for breakout_groups (true).
5. **Confirm Readiness**: After enabling a, b, d, f, call `ready()` to submit the final on-list.

## Cautions
- Do not assume device requirements based on names (e.g., "main lighting" is not automatically required unless large_meeting is true).
- Verify each device's necessity against up to two attributes (e.g., f is required for breakout_groups, not for training alone).
- Avoid enabling unnecessary devices (e.g., projector c is not required since presentation is false).

Current observations and environment feedback always override this skill.