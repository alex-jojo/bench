# Room Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with breakout groups, presentation, and remote attendees by turning on required devices and turning off others based on booking attributes.

## Possible Strategies
1. Identify devices required by breakout_groups, presentation, and remote_attendees.
2. Ensure these devices are on.
3. Turn off all other devices.
4. Confirm readiness via `ready()`.

## Retrieved Lessons
- **room-setup-policy-booking-attributes**: Devices are on if required by at most two attributes (e.g., presentation + remote_attendees → devices a, b, d).
- **multi-select-mr02-r03**: Breakout_groups requires devices e and f to be off.
- **room-configuration-policy-attribute-combinations**: Devices are on if required by at most two attributes; others are off.

## Execution Checklist
1. **Check device c**: If on, turn it off (not required by any attribute).
2. **Check device f**: If on, turn it off (breakout_groups requires it off).
3. **Verify devices a, b, d**: Ensure they are on (required by presentation and remote_attendees).
4. **Confirm all other devices (e, c, f) are off**.
5. Call `ready()` once all conditions are met.

## Cautions
- Only call `ready()` once all required devices are on and others off.
- Verify initial device states to avoid redundant actions.
- If a device is already in the correct state, do not toggle it.
- Over-setting devices may waste calls; prioritize required devices first.