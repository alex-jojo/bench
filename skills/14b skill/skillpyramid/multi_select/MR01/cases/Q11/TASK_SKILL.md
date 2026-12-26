# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for training sessions with remote attendees, breakout groups, and large meetings.

## Possible Strategies
Use meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine required devices via conditional evaluation of device requirements.

## Retrieved Lessons
- **device-configuration-logic**: Determine required devices based on meeting attributes (e.g., projector for presentation, video conferencing terminal for remote_attendees).
- **multi-select-mr01-r16**: Video conferencing terminal (d), door occupancy sign (b), and lectern amplification (e) are required for training with remote attendees and large meetings.
- **multi-select-mr01-r17**: Shared whiteboard link (f) is required for breakout_groups, and main lighting (a) may be required for large_meeting and breakout_groups.
- **multi-select-mr01-r05**: Projector (c) is required for presentation, main lighting (a) for large_meeting, and lectern amplification (e) for training.

## Execution Checklist
1. **Enable device d (Video conferencing terminal)** for `remote_attendees: true`.
2. **Enable device b (Door occupancy sign)** for `large_meeting: true`.
3. **Enable device e (Lectern amplification)** for `training: true`.
4. **Enable device f (Shared whiteboard link)** for `breakout_groups: true`.
5. **Enable device c (Projector)** for `presentation: true`.
6. **Confirm readiness** with `ready()` only when all required devices (b, c, d, e, f) are enabled.

## Cautions
- Do not assume device requirements based on device names alone; follow the fixed setup policy strictly.
- Verify each device against up to two attributes (e.g., projector for presentation and training).
- Avoid enabling devices not explicitly required by the policy (e.g., background music x, decorative lights y).
- Task failure may indicate missing or extra devices, so ensure exact matches with the required set.

Current observations and environment feedback always override this skill.