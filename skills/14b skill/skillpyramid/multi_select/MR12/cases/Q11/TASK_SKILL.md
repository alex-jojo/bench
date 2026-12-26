# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a training session with breakout groups, large meeting, presentation, remote attendees, and training attributes.

## Possible Strategies
Evaluate device requirements based on attribute combinations (breakout_groups, large_meeting, presentation, remote_attendees, training) against device requirements, enabling each required device once before confirming readiness.

## Retrieved Lessons
- **device-requirement-attributes**: Main lighting (a) is always required. Video conferencing terminal (d) is required for remote attendees. Projector (c) is needed for presentations. Door occupancy sign (b) is required for large meetings. Shared whiteboard link (f) is needed for breakout groups. Lectern amplification (e) is required for training sessions.
- **multi-select-mr12-r05**: Training sessions require video conferencing (d), projector (c), and main lighting (a). Door occupancy sign (b) may be required for large meetings.
- **multi-select-mr12-r11**: Training sessions require shared whiteboard link (f) even if not explicitly named in attributes.

## Execution Checklist
1. Enable **Main lighting (a)** as it is always required.
2. Enable **Video conferencing terminal (d)** because `remote_attendees` is true.
3. Enable **Projector (c)** because `presentation` is true.
4. Enable **Door occupancy sign (b)** because `large_meeting` is true.
5. Enable **Shared whiteboard link (f)** because `breakout_groups` is true.
6. Enable **Lectern amplification (e)** because `training` is true.
7. Confirm no extra devices are enabled beyond these.
8. Call `ready()` to confirm the room is ready with exactly these devices enabled.

## Cautions
- Do not assume device requirements based solely on device names.
- Follow the fixed setup policy strictly, even if it contradicts intuitive expectations.
- Each device must be evaluated independently based on up to two attributes.
- Ensure no devices are omitted (e.g., `f` for breakout groups) or included unnecessarily (e.g., decorative lights `y` or background music `x`).

Current observations and environment feedback always override this skill.