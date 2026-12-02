# Device Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting based on booking attributes, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the `large_meeting` attribute.
2. Adjust devices based on the policy (up to two attributes per device).
3. Turn off devices not required by the booking attributes.

## Retrieved Lessons
- **Device Configuration**: For `large_meeting: true`, devices `a`, `c`, and `e` are typically required (based on historical patterns).
- **Attribute Exclusion**: Devices like `f` and `y` are not required for a large meeting with no remote attendees or breakout groups.

## Execution Checklist
1. **Check device `a`**: If off, turn it on (required for large meetings).
2. **Check devices `f` and `y`**: If on, turn them off (not required for this booking).
3. **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- Initial device states may already match targets; verify each switch's required status.
- If `a` is already on, no action is needed. Similarly, if `f` or `y` are off, no changes are required.
- The policy allows devices to be required by up to two attributes, but this booking only has `large_meeting: true`.

Current observations and environment feedback always override this skill.