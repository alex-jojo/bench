# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room when all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, ensuring no devices are on and confirming readiness.

## Possible Strategies
- Identify devices currently on (from the initial observation).
- Turn off all devices that are on, as no attributes require them to be on.
- Call `ready()` once all devices are off.

## Retrieved Lessons
- **device-configuration-and-setup-based-on-booking-attributes**: When no attributes are true, devices should be off.
- **multi-select-mr03-r11**: Devices are turned off when attributes are false, as their initial state was incorrect.
- **multi-select-mr03-r17**: Devices not tied to attributes remain off, aligning with the policy.

## Execution Checklist
1. **Check current devices**: Confirm devices a, b, d, e are on (from initial observation).
2. **Turn off device a**: Call `set_device("a", false)`.
3. **Turn off device b**: Call `set_device("b", false)`.
4. **Turn off device d**: Call `set_device("d", false)`.
5. **Turn off device e**: Call `set_device("e", false)`.
6. **Confirm readiness**: Call `ready()` once all devices are off.

## Cautions
- Ensure no devices are left on when attributes are false. Verify initial state matches target before calling `ready()`.
- If a device is already off, avoid redundant calls to `set_device`.
- Only call `ready()` once all required devices are off and no others are on.