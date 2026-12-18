# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups, presentations, and remote attendees by evaluating device requirements based on the given attributes.

## Possible Strategies
1. Enable **Video Conferencing Terminal (d)** for remote attendees.
2. Enable **Door Occupancy Sign (b)** as it is always required.
3. Enable **Shared Whiteboard Link (f)** for breakout groups.
4. Verify no additional devices are needed based on the current attributes.

## Retrieved Lessons
- **Video Conferencing Terminal (d)** is required for remote attendees (from `device-configuration-for-training-with-remote-attendees-and-breakout-groups`).
- **Door Occupancy Sign (b)** is always required (from `device-configuration-for-training-with-remote-attendees-and-breakout-groups`).
- **Shared Whiteboard Link (f)** is required for breakout groups (from `device-requirements-training-breakout-large`).

## Execution Checklist
- **Enable Video Conferencing Terminal (d)** for remote attendees.
- **Enable Door Occupancy Sign (b)** as a mandatory device.
- **Enable Shared Whiteboard Link (f)** for breakout groups.
- **Call ready()** to confirm room readiness.

## Cautions
- Avoid enabling **Projector (c)** or **Lectern Amplification (e)** since the video conferencing terminal (d) is already active, and presentation needs are covered by the terminal.
- Do not enable **Background Music (x)** or **Decorative Lights (y)** as they are not required for this configuration.
- Ensure no extraneous devices are enabled beyond the required set.

Current observations and environment feedback always override this skill.