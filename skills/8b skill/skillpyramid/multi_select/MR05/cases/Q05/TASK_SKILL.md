# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for remote attendees by adjusting device states according to the booking attributes and policy rules.

## Possible Strategies
1. **Activate essential devices** for remote attendance based on policy rules.
2. **Deactivate non-essential devices** that are not required for the current setup.
3. **Verify device states** against the target configuration before confirming readiness.

## Retrieved Lessons
- **Device 'd' must be on** when `remote_attendees` is true (from multi-select-mr05-r05).
- **Devices 'a' and 'b' are always on** regardless of attributes (from multi-select-mr05-r05).
- **Device 'x' should be off** if not required by any attribute (implied by policy and device-configuration-breakout-groups).

## Execution Checklist
- **Check if 'b' is on**: If off, call `set_device("b", true)`.
- **Check if 'd' is on**: If off, call `set_device("d", true)`.
- **Check if 'x' is off**: If on, call `set_device("x", false)`.
- **Confirm final state** includes `a`, `b`, `d` (on) and excludes `x` (off).
- Call `ready()` when all required devices are on and others are off.

## Cautions
- **Avoid overriding** devices already in the correct state.
- **Verify device dependencies** for remote attendance (e.g., 'd' is critical for remote connectivity).
- **Do not activate** devices not specified in the policy for the current attributes.
Current observations and environment feedback always override this skill.