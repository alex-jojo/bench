# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device activation based on meeting attributes for training sessions with breakout groups, large meetings, presentations, and remote attendees.

## Possible Strategies
Evaluate meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) against a fixed policy to determine required devices. Enable each required device sequentially, then confirm readiness.

## Retrieved Lessons
- **attribute-based-device-activation**: Uses meeting attributes to determine device requirements. For example, main lighting (a) is enabled for large meetings, video conferencing (d) for remote attendees, and shared whiteboard (f) for breakout groups.
- **multi-select-mr03-r04**: Confirmed success with devices a, b, d, e, f for training sessions with breakout groups. However, this scenario also includes presentation and remote attendees, which may require additional devices.

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meetings (`large_meeting=true`).
2. **Enable door occupancy sign (b)**: Required for large meetings or remote attendees (`large_meeting=true` or `remote_attendees=true`).
3. **Enable projector (c)**: Required for presentations (`presentation=true`).
4. **Enable video conferencing terminal (d)**: Required for remote attendees (`remote_attendees=true`).
5. **Enable lectern amplification (e)**: Required for presentations or training (`presentation=true` or `training=true`).
6. **Enable shared whiteboard link (f)**: Required for breakout groups or training (`breakout_groups=true` or `training=true`).
7. **Confirm readiness**: Call `ready()` after enabling all required devices (a, b, c, d, e, f).

## Cautions
- Do not assume device requirements based solely on device names matching meeting attributes.
- The policy may require devices for reasons unrelated to obvious attributes (e.g., `d` might be required even without remote attendees).
- Always follow the fixed setup policy, which may differ from intuitive expectations.

Current observations and environment feedback always override this skill.