# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with remote attendees (`remote_attendees: true`) by applying attribute-based device state rules. Ensure all required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: Based on `remote_attendees: true` and other attributes (`presentation: false`, `training: false`, `large_meeting: false`, `breakout_groups: false`), determine required devices.
2. **Adjust Initial State**: Turn off devices not required for the configuration (e.g., `x`, `y`).
3. **Confirm Readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **room-setup-large-meeting-remote**: When `remote_attendees: true` and `large_meeting: true`, devices `a`, `b`, and `e` are on. However, since `large_meeting: false` in this case, this rule does not apply.
- **multi-select-mr04-r17**: For `remote_attendees: true` without `large_meeting`, devices `a`, `b`, and `d` are required. This aligns with the current booking attributes.
- **multi-select-mr04-r16**: When `remote_attendees: true` and `presentation: true`, devices `x` and `f` are turned off. This suggests `x` is not required here.

## Execution Checklist
- **Step 1**: Verify initial device states: `a`, `b`, `d` are on (already correct). `x` and `y` are on (need to be turned off).
- **Step 2**: Call `set_device("x", false)` to turn off `x`.
- **Step 3**: Call `set_device("y", false)` to turn off `y`.
- **Step 4**: Call `ready()` to confirm the room is ready.

## Cautions
- **Device Specificity**: `x` and `y` are not explicitly required by the policy, so they should be turned off even if they were initially on.
- **Attribute Prioritization**: Focus only on `remote_attendees: true` since other attributes are false.
- **Incremental Verification**: Confirm each device change step-by-step to avoid errors.
- **Final Confirmation**: Reserve one call for `ready()` to ensure all devices match the target state.

Current observations and environment feedback always override this skill.