# Device Selection Based on Presentation Attribute

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a presentation-based booking, ensuring only necessary devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Identify required devices**: Use the `presentation` attribute (true) to determine essential equipment.
2. **Apply venue policy**: Follow fixed rules for device enablement based on attributes.
3. **Confirm readiness**: Validate the final on-list includes exactly the required devices.

## Retrieved Lessons
- **Projector (c)** is required for presentations (confirmed in multi-select MR05-R02).
- **Main lighting (a)** and **door occupancy sign (b)** are not required when `large_meeting` is false.
- **Video conferencing terminal (d)** and **shared whiteboard link (f)** are unnecessary for this booking.

## Execution Checklist
1. **Check attributes**: `presentation` is true, others are false.
2. **Enable projector (c)**: Required for the presentation.
3. **Confirm no extra devices**: Do not enable `a`, `b`, `d`, `f`, `x`, or `y` as they are not required.
4. **Call `ready()`**: After enabling `c`, confirm the on-list contains only `c`.

## Cautions
- **Policy override**: Venue rules may require additional devices not explicitly tied to attributes. Verify against fixed setup policies.
- **Avoid over-enablement**: Extra devices (e.g., `a`, `b`) may cause failure as seen in historical trajectories.
- **Use only necessary devices**: Do not include devices like `x` (background music) or `y` (decorative lights) unless explicitly required.

Current observations and environment feedback always override this skill.