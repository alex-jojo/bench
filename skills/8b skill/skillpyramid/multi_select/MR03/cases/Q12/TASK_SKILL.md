# Configure Room for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes and initial states, ensuring required devices are on and others are off for remote meetings.

## Possible Strategies
1. Use the device configuration rules from `device-configuration-by-attributes` to determine target states.
2. Compare current on-list with target states.
3. Adjust switches for mismatched devices.
4. Confirm readiness by calling `ready()`.

## Retrieved Lessons
- **device-configuration-by-attributes** provides explicit rules for device states based on attributes like `remote_attendees`, `large_meeting`, and others. For example:
  - Device 'x' and 'y' must be **off** when `remote_attendees` is true.
  - Device 'd' must be **off** when `breakout_groups` is false.
  - Always-on devices like 'a' and 'b' remain unchanged unless explicitly required by attributes.

## Execution Checklist
- **Check device 'd'**: Must be off (current state: on) → set to off.
- **Check device 'x'**: Must be off (current state: on) → set to off.
- **Check device 'y'**: Must be off (current state: on) → set to off.
- **Verify all other devices**: 'a' and 'b' are always on; 'c', 'e', 'f' are off by default.
- **Call ready()**: Only after all required devices are on and others are off.

## Cautions
- Prioritize `large_meeting` over `remote_attendees` for conflicting devices like 'y'.
- Do not modify always-on devices ('a' and 'b') unless explicitly required by attributes.
- Ensure no device is left in an incorrect state after adjustments.
Current observations and environment feedback always override this skill.