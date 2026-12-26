# Configure Room for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring devices are on/off based on booking attributes and policy rules.

## Possible Strategies
1. Identify required devices based on booking attributes (remote_attendees is true, others are false).
2. Adjust device states to match policy requirements (devices a, b, c on; d, x off).
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Maps attributes to device states (e.g., remote_attendees → a, b, c on).
- **multi-select-mr06-r09**: Confirms that when remote_attendees is true, devices a, b, c must be on, and d, x off.

## Execution Checklist
1. Check if device `x` is on. If yes, call `set_device("x", false)`.
2. Check if device `b` is on. If not, call `set_device("b", true)`.
3. Check if device `c` is on. If not, call `set_device("c", true)`.
4. Confirm all required devices (a, b, c) are on and others (d, x) are off. Call `ready()`.

## Cautions
- Only adjust devices explicitly required by booking attributes (remote_attendees).
- Ensure no device is left on unnecessarily (e.g., `x` should be off).
- Verify device catalog mappings for accuracy before making changes.
- If all switches start correct, call `ready()` immediately.

Current observations and environment feedback always override this skill.