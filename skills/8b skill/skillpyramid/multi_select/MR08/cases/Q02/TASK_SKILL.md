# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and enable the required devices for a meeting room setup based on the provided attributes, ensuring the room is ready for the event.

## Possible Strategies
1. **Evaluate Presentation Needs**: Since `presentation` is true, enable the **Projector (c)** as it is always required for presentations.
2. **Check Remote Attendees**: `remote_attendees` is false, so the **Video Conferencing Terminal (d)** is not required.
3. **Assess Meeting Size**: `large_meeting` is false, so avoid enabling devices for large groups.
4. **Training Status**: `training` is false, so exclude training-specific devices.
5. **Breakout Groups**: `breakout_groups` is false, so no need for shared whiteboard links or breakout-specific equipment.

## Retrieved Lessons
- **Projector (c)** is always required for a presentation (`presentation = true`).
- **Video Conferencing Terminal (d)** is never required when `remote_attendees = false`.
- **Main Lighting (a)** and **Door Occupancy Sign (b)** are not explicitly required by the attributes and should be excluded to avoid unnecessary enablement.
- **Lectern Amplification (e)** and **Shared Whiteboard Link (f)** are not required for small meetings without breakout groups.
- **Background Music (x)** and **Decorative Lights (y)** are explicitly excluded based on historical task failure evidence.

## Execution Checklist
1. **Enable Projector (c)**: Confirm `presentation = true` requires this device.
2. **Verify No Unnecessary Devices**: Ensure `d`, `a`, `b`, `e`, `f`, `x`, and `y` are not enabled.
3. **Call ready()**: Confirm the room is ready once all required devices are enabled.

## Cautions
- Avoid enabling devices not explicitly required by the attributes.
- Do not assume device requirements based on names; strictly follow policy constraints.
- Exclude `x` and `y` to prevent task failure as they are not required here.

Current observations and environment feedback always override this skill.