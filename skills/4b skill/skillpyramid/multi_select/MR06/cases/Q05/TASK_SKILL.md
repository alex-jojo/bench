# Setup Meeting Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To configure the meeting room for remote attendees by enabling required devices and confirming readiness.

## Possible Strategies
1. **Identify required devices** based on the `remote_attendees` attribute and other contextual factors.
2. **Enable devices** one by one using `enable_device(device)`.
3. **Confirm readiness** by calling `ready()` after all required devices are enabled.

## Retrieved Lessons
- **Remote attendees** require the **Video Conferencing Terminal (d)**.
- **Main lighting (a)** is universally required for any meeting.
- **Door occupancy sign (b)** is not explicitly required in this scenario.
- **Projector (c)** is not needed since there is no presentation or training.
- **Shared whiteboard link (f)** is not required as there is no presentation or breakout groups.

## Execution Checklist
1. **Check attributes**: Confirm `remote_attendees` is true and other relevant attributes (presentation, training, large_meeting, breakout_groups) are false.
2. **Enable Main Lighting (a)**: Use `enable_device("a")`.
3. **Enable Video Conferencing Terminal (d)**: Use `enable_device("d")`.
4. **Confirm readiness**: Call `ready()` after all required devices are enabled.

## Cautions
- Ensure no unnecessary devices are enabled (e.g., door occupancy sign, projector, whiteboard link).
- Verify that the final on-list contains exactly the required devices before calling `ready()`.
- The episode allows 12 calls, including rejected calls and submission. Stay within the limit.