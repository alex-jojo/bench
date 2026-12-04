# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices according to the booking attributes and fixed setup policy when no active flags are present.

## Possible Strategies
When no booking attributes are true (all false), evaluate each device's required state based on policy rules. Turn off all devices that are not explicitly required by any attributes. Confirm readiness when all devices match the target state.

## Retrieved Lessons
- **multi-select-mr08-r13**: Device handling for breakout groups (even though not active here) suggests that when attributes are false, devices like y should be off.
- **multi-select-mr08-r19**: Device state adjustments for training/breakout scenarios indicate that when attributes are false, devices like a, e, and y should be off if not required by other rules.
- **multi-select-mr08-r02**: Optimization for breakout group configurations implies that when attributes are false, devices like a, d, and x should be off unless required by other rules.

## Execution Checklist
1. Evaluate current on-list: Devices a, b, d, e are on.
2. Since no booking attributes are true (presentation, remote_attendees, training, large_meeting, breakout_groups are all false), determine if any devices are required to be on or off based on policy.
3. According to the policy, devices are required based on attributes. Since none are active, no devices should be on.
4. Turn off devices a, b, d, and e one at a time using `set_device(device, false)`.
5. After all devices are off, call `ready()` to confirm the room is ready.

## Cautions
- Avoid assuming device requirements when booking attributes are false; strictly follow policy rules.
- Ensure that devices not explicitly required by any attributes are turned off.
- Verify that the final on-list is empty after all devices are turned off.

Current observations and environment feedback always override this skill.