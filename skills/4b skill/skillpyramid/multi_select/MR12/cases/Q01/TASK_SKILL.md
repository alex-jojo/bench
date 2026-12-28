# Device Allocation Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level pattern for determining required devices in training and meeting bookings by applying attribute-driven rules to a fixed setup policy.

## Possible Strategies
- Evaluate each device against the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Devices are required if they align with at most two attributes.
- Since all attributes are false in this scenario, no devices are required.

## Retrieved Lessons
- **device-alloc-attr-based**: Directly guides the evaluation of devices against attributes.
- **multi-select-mr12-r04**: Highlights that devices like `e` (Lectern amplification) may be included even without explicit attributes.
- **multi-select-mr12-r14**: Confirms that devices like `a` (Main lighting) are required for large meetings, but in this case, `large_meeting` is false.
- **multi-select-mr12-r13**: Emphasizes that devices not tied to explicit attributes (e.g., `b`, `f`) may be incorrectly enabled.

## Execution Checklist
- Check all attributes: `presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups` are all `false`.
- No device is required if none of the attributes are true.
- Confirm the on-list is empty (no devices enabled).
- Call `ready()` to confirm the room is ready.

## Cautions
- Ensure no device is enabled unless it aligns with at most two attributes.
- Verify that all attributes are false in this scenario to confirm no devices are required.
- If any attribute is true, follow the corresponding device allocation rules.