# Device Configuration for Training Breakout Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions with breakout groups, large meetings, and presentations based on attribute-driven rules.

## Possible Strategies
1. Use attribute-based rules from retrieved skills to determine required devices.
2. Enable main lighting (a) always, door occupancy sign (b) for large meetings, projector (c) for presentations, lectern amplification (e) for training, and shared whiteboard link (f) for breakout groups.
3. Verify against historical records that exclude unnecessary devices like video conferencing (d) when remote_attendees is false.

## Retrieved Lessons
- **device-requirement-attributes**: Confirms main lighting (a) is always required, and breakout_groups (true) requires shared whiteboard link (f).
- **multi-select-mr12-r11**: Training sessions explicitly require shared whiteboard link (f), as its absence caused task failure.
- **multi-select-mr12-r09**: Training with presentation and large meeting requires a, b, c, e, but excludes d when remote_attendees is false.

## Execution Checklist
1. Enable main lighting (a) – always required.
2. Enable door occupancy sign (b) – required for large_meeting = true.
3. Enable projector (c) – required for presentation = true.
4. Enable lectern amplification (e) – required for training = true.
5. Enable shared whiteboard link (f) – required for breakout_groups = true.
6. Confirm no extra devices (d, x, y) are enabled.
7. Call ready() when all required devices (a, b, c, e, f) are enabled.

## Cautions
- Do not assume devices like video conferencing (d) are required unless remote_attendees = true.
- Verify that shared whiteboard link (f) is included for breakout_groups, even if not explicitly named in the attribute.
- Ensure no devices are enabled beyond those justified by the current attribute set (breakout_groups, large_meeting, presentation, training).

Current observations and environment feedback always override this skill.