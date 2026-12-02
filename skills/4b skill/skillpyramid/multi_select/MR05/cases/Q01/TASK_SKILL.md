# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to ensure devices are set to the correct state.

## Possible Strategies
1. **Analyze Booking Attributes**: Check which attributes are true/false to determine required devices.
2. **Apply Policy Rules**: Turn on devices required by attributes and turn off others not required.
3. **Validate Configuration**: Confirm all required devices are on and others are off using `ready()`.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Maps attributes to device states.
- **multi-select-mr05-r17**: Confirms that when attributes are false, devices should be off.

## Execution Checklist
1. **Check Initial State**: Verify which devices are currently on (from the on-list).
2. **Turn Off Unnecessary Devices**: For each device in the on-list, set it to off if it's not required by any true attribute.
3. **Call ready()**: Confirm the room is ready once all devices are in the correct state.

## Cautions
- If all attributes are false, no devices should be on. Always verify initial state matches target before proceeding.
- Only use `set_device` for devices in the on-list. Do not attempt to turn off devices not in the on-list.
- Ensure `ready()` is called exactly once to finalize the configuration.

Current observations and environment feedback always override this skill.