# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting room setup based on the provided attributes, enabling devices sequentially and confirming readiness.

## Possible Strategies
When no active flags (presentation, remote_attendees, training, large_meeting, breakout_groups) are set, follow the core in-person setup pattern. This includes enabling essential devices like main lighting and door occupancy sign if required by the policy, and confirming readiness.

## Retrieved Lessons
- **Core In-Person Setup**: When all flags are false, the room setup is minimal. Main lighting (a) is always required, and the door occupancy sign (b) is enabled for in-person attendance.
- **No Breakout Groups**: Since breakout_groups is false, shared whiteboard link (f) is not required.
- **No Training or Presentations**: Projector (c), lectern amplification (e), and video conferencing terminal (d) are not needed.
- **No Large Meetings**: Door occupancy sign (b) is not required for large groups, but it's enabled for in-person attendance.

## Execution Checklist
1. **Enable Main Lighting (a)**: Always required for room illumination.
2. **Enable Door Occupancy Sign (b)**: Indicates in-person attendance.
3. **Verify Final Setup**: Confirm the on-list contains only required devices and call `ready()`.

## Cautions
- Avoid enabling devices not required by the attributes.
- Ensure no unnecessary devices (e.g., projector, video conferencing terminal) are included.
- If all flags are false, the room may be ready without additional devices.

Current observations and environment feedback always override this skill.