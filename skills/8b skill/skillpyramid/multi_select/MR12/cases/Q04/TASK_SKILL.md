# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and enable the required devices for a meeting room setup based on attributes like presentation, remote attendees, and breakout groups.

## Possible Strategies
1. **Identify required devices** based on the attributes: `presentation = true`, `remote_attendees = true`, and `breakout_groups = true`.
2. **Enable devices sequentially** using the `enable_device` tool.
3. **Confirm room readiness** by calling `ready()` and verifying the final device configuration.

## Retrieved Lessons
- **Video conferencing terminal (d)** is required for `remote_attendees = true` (from `device-requirements-for-training-with-remote-attendees-presentation`).
- **Projector (c)** is required for `presentation = true` (implied by the catalog and policy).
- **Shared whiteboard link (f)** is required for `breakout_groups = true` (from `device-requirements-for-training-with-remote-attendees-presentation`).
- **Main lighting (a)** is not required here as `training = false` (contrary to some skills, as training-specific devices are excluded).
- **Door occupancy sign (b)** and **lectern amplification (e)** are not required due to `large_meeting = false` and `training = false`.

## Execution Checklist
1. **Enable "Projector" (c)** for the presentation.
2. **Enable "Video conferencing terminal" (d)** for remote attendees.
3. **Enable "Shared whiteboard link" (f)** for breakout groups.
4. **Call `ready()`** to confirm the configuration.

## Cautions
- Avoid enabling devices not explicitly required by the attributes (e.g., `a`, `b`, `e`).
- Do not assume device requirements based on names alone (e.g., `a` is not required here despite some skills suggesting otherwise).
- Ensure no extra devices are enabled beyond the identified requirements.

Current observations and environment feedback always override this skill.