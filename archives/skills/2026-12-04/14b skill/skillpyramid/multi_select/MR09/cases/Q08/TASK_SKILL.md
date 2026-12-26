# Meeting Room Setup for Large Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for large meetings based on booking attributes, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify required devices based on `large_meeting` and `breakout_groups` status.
2. Adjust device states to match policy requirements for large meetings.
3. Confirm readiness by calling `ready()` once all devices are in correct state.

## Retrieved Lessons
- **multi-select-mr09-r17** provides guidance for device configuration when `presentation`, `remote_attendees`, and `large_meeting` are true, but these attributes are false in the current context.
- **multi-select-mr09-r11** indicates that when `breakout_groups` is true, devices `f` and `y` must be off. Since `breakout_groups` is false here, this rule does not apply directly, but similar logic may suggest `f` and `y` should be on unless otherwise specified.

## Execution Checklist
1. **Check Booking Attributes**: Confirm `large_meeting` is true and `breakout_groups` is false.
2. **Adjust Device States**:
   - Ensure devices required for large meetings are on (e.g., `c`, `e`, `f` based on initial observation).
   - Turn off devices not required for large meetings (e.g., `y` if it is not part of the required setup).
3. **Verify Configuration**: Use `ready()` to confirm all devices are in the correct state.

## Cautions
- The exact policy for device states in large meetings is not explicitly defined; rely on patterns from similar scenarios.
- Avoid assumptions about device roles not explicitly stated in the policy.
- If `breakout_groups` were true, additional rules would apply, but they are not relevant here.

Current observations and environment feedback always override this skill.