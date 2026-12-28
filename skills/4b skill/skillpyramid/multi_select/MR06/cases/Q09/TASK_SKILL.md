# Setup for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for training sessions with large groups, ensuring all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. Identify devices required for training and large meetings based on attributes and venue policy.
2. Enable each required device one at a time.
3. Confirm room readiness with `ready()` call.

## Retrieved Lessons
- **multi-select-mr06-r05**: Large meetings require main lighting (a) and video conferencing (d) for remote attendance, with door occupancy sign (b) and shared whiteboard link (f) as part of the fixed setup.
- **multi-select-mr06-r06**: Training sessions with large groups require main lighting (a), door occupancy sign (b), lectern amplification (e), and shared whiteboard link (f).
- **multi-select-mr06-r17**: Training with large groups and remote attendees requires video conferencing (d), lectern amplification (e), and main lighting (a).

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings and training sessions.
2. **Enable Door Occupancy Sign (b)**: Part of the fixed setup policy for training rooms.
3. **Enable Video Conferencing Terminal (d)**: Required for large meetings, even without remote attendees.
4. **Enable Shared Whiteboard Link (f)**: Required for collaborative tools in training sessions.
5. **Call `ready()`**: Confirm the room is ready after all required devices are enabled.

## Cautions
- Policy may differ from expectations; verify device requirements against attributes, not just names.
- Door occupancy sign (b) is included in the final on-list but not explicitly tied to any attribute. Its inclusion may reflect a fixed policy.
- Lectern amplification (e) is not required if there is no presentation, but it may be included in the fixed setup.
- Ensure no unnecessary devices are enabled, as they may cause failure.