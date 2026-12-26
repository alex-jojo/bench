# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with breakout groups, large meetings, presentations, remote attendees, and training, following a fixed policy that evaluates each device against up to two meeting attributes.

## Possible Strategies
1. Enable main lighting as a foundational requirement.
2. Evaluate each of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine required devices.
3. Enable devices based on attribute triggers: projector for presentations, video conferencing for remote attendees, lectern amplification for training, door occupancy sign for large meetings, and shared whiteboard for breakout groups.
4. Confirm room readiness with the exact required device set.

## Retrieved Lessons
- **enable-main-lighting-on-room-ready**: Main lighting (a) is a foundational requirement for all meetings.
- **meeting-attribute-based-device-configuration**: Devices are conditionally enabled based on meeting attributes (e.g., projector for presentations, video conferencing for remote attendees).
- **multi-select-mr07-r15**: Training sessions with breakout groups require specific devices (a, b, c, e, f), but this skill's context does not fully align with the current scenario.

## Execution Checklist
1. **Enable main lighting (a)** using `enable_device("a")` as a foundational requirement.
2. **Enable projector (c)** if `presentation = true`.
3. **Enable video conferencing terminal (d)** if `remote_attendees = true`.
4. **Enable lectern amplification (e)** if `training = true`.
5. **Enable door occupancy sign (b)** if `large_meeting = true`.
6. **Enable shared whiteboard link (f)** if `breakout_groups = true`.
7. **Confirm the on-list contains exactly `a`, `b`, `c`, `d`, `e`, `f`** before calling `ready()`.

## Cautions
- Do not assume device requirements based on names alone; follow the fixed policy strictly.
- Verify each device against the five attributes to avoid omissions or extras.
- Avoid enabling devices not explicitly required by the policy (e.g., `x` or `y`).
- Ensure the final on-list matches the required devices exactly to avoid task failure.

Current observations and environment feedback always override this skill.