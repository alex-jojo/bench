# Device Selection Based on Training and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To determine and enable the required devices for a training session with a large meeting based on the booking attributes and venue policies.

## Possible Strategies
1. **Identify Required Devices**: Based on the attributes `training: true`, `large_meeting: true`, and `breakout_groups: false`, determine which devices are necessary.
2. **Apply Venue Policies**: Use the fixed setup policy to ensure all required devices are enabled.
3. **Enable Devices**: Activate the identified devices one by one.
4. **Confirm Readiness**: Validate that the final on-list contains exactly the required devices and call `ready()`.

## Retrieved Lessons
- **Training sessions** typically require a projector (c) and shared whiteboard link (f).
- **Large meetings** necessitate main lighting (a) and may require a door occupancy sign (b) per fixed policy.
- **Breakout groups** are not applicable here, so devices related to them (e.g., video conferencing terminal d) are not needed.

## Execution Checklist
1. **Check Attributes**: Confirm `training` is true and `large_meeting` is true.
2. **Enable Main Lighting (a)**: Required for a large meeting.
3. **Enable Door Occupancy Sign (b)**: Per fixed policy, even if not explicitly tied to attributes.
4. **Enable Shared Whiteboard Link (f)**: Required for training sessions.
5. **Call `ready()`**: After enabling all required devices, confirm the room is ready.

## Cautions
- **Avoid Assumptions**: Do not enable devices based on their names alone; follow the policy and attribute combinations.
- **Fixed Policy**: The door occupancy sign (b) may be required regardless of attributes.
- **Training Requirements**: Even without a presentation, a shared whiteboard link (f) is necessary for training.
- **Large Meeting Adjustments**: Main lighting (a) is required for a large group, but background music (x) is not explicitly needed here.

Current observations and environment feedback always override this skill.