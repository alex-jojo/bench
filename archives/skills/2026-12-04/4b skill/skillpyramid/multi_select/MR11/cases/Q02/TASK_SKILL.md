# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (presentation, training, large_meeting, breakout_groups, remote_attendees) to ensure the room is ready for the event.

## Possible Strategies
1. Map booking attributes to device requirements using the venue's fixed setup policy.
2. Adjust devices to match target states derived from attributes.
3. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **device-setup-booking-attributes**: Maps attributes to devices (e.g., presentation → devices a, b, e).
- **multi-select-mr11-r12**: Training and presentation require devices a, b, c. However, training is false here, so this skill is not applicable.
- **multi-select-mr11-r09**: Presentation requires devices a, b, e. Large_meeting is false, so d is not required.

## Execution Checklist
- **Check current on-list**: Devices a, b, d, e are on.
- **Determine required devices**: Presentation (true) requires a, b, e. Large_meeting (false) and breakout_groups (false) mean d is not required.
- **Adjust devices**: Turn off device d if it is on.
- **Call ready()**: Confirm all required devices (a, b, e) are on and others (d) are off.

## Cautions
- Only adjust devices that are required by the booking attributes.
- If a device is initially on but not required, turn it off.
- Ensure no other devices are left on beyond those required by the attributes.
- The final on-list must match the target state derived from the booking attributes.