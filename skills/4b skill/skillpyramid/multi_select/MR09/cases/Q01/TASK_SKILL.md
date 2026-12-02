# Setup Room for Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes. When all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, no devices should be on. Turn off any devices currently on and confirm readiness.

## Possible Strategies
1. Identify devices currently on (from the on-list).
2. Turn off each device one at a time using `set_device(device, false)`.
3. Call `ready()` once all devices are off.

## Retrieved Lessons
- **device-setup-policy-based-on-booking-attributes**: Maps attributes to device states. When all attributes are false, no devices should be on.
- **multi-select-mr09-r01**: Handles device states when attributes are false. Devices should be off if not required by any attribute.

## Execution Checklist
1. Check the current on-list (e.g., ["a", "b", "d", "e"]).
2. For each device in the on-list:
   - Call `set_device(device, false)`.
   - Verify the device is off in the updated on-list.
3. After all devices are off, call `ready()`.

## Cautions
- Ensure no devices are left on when attributes are false.
- Verify device states step-by-step to avoid invalid calls.
- If a device is already off, setting it to false again is a no-op but confirms compliance with the policy.
- The `ready()` call must be made only after all devices are off, even if the initial state already matches the target.

Current observations and environment feedback always override this skill.