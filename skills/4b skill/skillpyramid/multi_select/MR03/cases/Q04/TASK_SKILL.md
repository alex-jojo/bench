# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with breakout groups, presentation, and remote attendees. Ensure devices are on based on the venue's policy and booking attributes.

## Possible Strategies
1. Identify devices linked to breakout_groups, presentation, and remote_attendees.
2. Verify current device states match policy requirements.
3. Adjust devices as needed.
4. Confirm room is ready with `ready()`.

## Retrieved Lessons
- **Breakout groups and presentation** require devices `a`, `b`, `c`, `d`, `e` to be on (from `multi-select-mr03-r17`).
- **Remote attendees** demand devices `a` and `b` to be on (from `multi-select-mr03-r17`).
- **Policy rules out** devices not explicitly tied to attributes (from `device-configuration-and-setup-based-on-booking-attributes`).

## Execution Checklist
1. **Check device c**: If not on, set it to on using `set_device("c", true)`.
2. **Confirm all required devices are on**: Devices `a`, `b`, `c`, `d`, `e` must be on; others (e.g., `f`) must be off.
3. **Call `ready()`**: Once all required devices are on and others are off.

## Cautions
- Only adjust devices explicitly tied to booking attributes (breakout_groups, presentation, remote_attendees).
- Do not assume devices not mentioned in the catalog are required.
- If device c is already on, no action is needed. If it’s off, turn it on.
- The final on-list must match the target state defined by the policy and attributes.

Current observations and environment feedback always override this skill.