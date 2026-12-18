# Setup Meeting Room with No Active Flags

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room with no active flags by determining required devices based on attribute-to-device mappings and confirming room readiness.

## Possible Strategies
1. Evaluate all meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to identify required devices.
2. Enable devices based on attribute-to-device mappings for active flags.
3. Confirm room readiness by calling the `ready()` function.

## Retrieved Lessons
- **attribute-to-device-mappings**: Devices are required based on attribute values, not names. No device is tied to more than two attributes.
- **multi-select-mr07-r07**: The door occupancy sign (b) is enabled in specific scenarios but not required here due to inactive flags.
- **multi-select-mr07-r16**: Large meetings require specific devices, but this scenario has `large_meeting = false`.

## Execution Checklist
1. **Check Attributes**: Confirm all attributes are inactive (`presentation = false`, `remote_attendees = false`, `training = false`, `large_meeting = false`, `breakout_groups = false`).
2. **Device Requirements**: Since no attributes are active, no devices are required based on the mappings.
3. **Enable Devices**: No devices need to be enabled as none are required.
4. **Confirm Readiness**: Call `ready()` to confirm the room is ready with an empty on-list.

## Cautions
- Assumes no active flags; no devices are required based on the provided policy.
- If additional devices are required by default (e.g., main lighting), this skill does not account for them. Verify the venue's fixed setup policy for such cases.
- The final `ready()` call confirms the room is ready with the correct device configuration.

Current observations and environment feedback always override this skill.