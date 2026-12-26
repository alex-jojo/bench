# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings, trainings, or presentations based on attributes (presentation, training, breakout_groups, etc.) using conditional logic derived from historical records.

## Possible Strategies
1. Parse meeting attributes (presentation, training, breakout_groups, large_meeting, remote_attendees)
2. Map attributes to required devices using configuration logic from historical records
3. Enable devices sequentially, verifying each step
4. Confirm readiness only when the on-list matches required devices

## Retrieved Lessons
- **device-configuration-logic**: Requires cross-referencing meeting attributes with device requirements (e.g., projector for presentation, video conferencing terminal for remote_attendees).
- **multi-select-mr01-r17**: Confirms shared whiteboard link (f) is required for breakout_groups, door occupancy sign (b) for large_meeting, and main lighting (a) for large_meeting + breakout_groups.
- **multi-select-mr01-r05**: Lectern amplification (e) is required for training, projector (c) for presentation.

## Execution Checklist
1. **Enable `b` (Door occupancy sign)** for large_meeting (true).
2. **Enable `f` (Shared whiteboard link)** for breakout_groups (true).
3. **Enable `e` (Lectern amplification)** for training (true).
4. **Enable `c` (Projector)** for presentation (true).
5. **Enable `a` (Main lighting)** for large_meeting (true) and breakout_groups (true).
6. **Do not enable `d` (Video conferencing terminal)** as remote_attendees (false).
7. **Do not enable `x`/`y` (Background music/Decorative lights)** as they were excluded in successful configurations.
8. **Call `ready()`** only when all required devices (a, b, c, e, f) are enabled.

## Cautions
- Do not assume device requirements based solely on device names (e.g., projector may not be required for presentation if policy rules exclude it).
- Verify attribute-device mappings against explicit policy rules (e.g., main lighting may only be required with both large_meeting and breakout_groups).
- Avoid enabling devices not explicitly required by the configuration logic (e.g., video conferencing terminal when remote_attendees is false).

Current observations and environment feedback always override this skill.