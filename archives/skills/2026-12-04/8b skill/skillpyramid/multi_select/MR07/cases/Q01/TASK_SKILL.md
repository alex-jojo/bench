# Setup Room for Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room by adjusting device states according to booking attributes and initial observation, ensuring all required devices are on and others are off.

## Possible Strategies
1. **Analyze Booking Attributes**: Since no active flags are set, all attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. **Determine Required Devices**: Based on the policy, no devices are required when all attributes are false. Thus, all devices should be off.
3. **Adjust Initial State**: Turn off devices currently on (a, b, d, e) and confirm readiness.

## Retrieved Lessons
- **Device State Logic**: From `enable-devices-a-b-breakout-groups` and `multi-select-mr07-r08`, devices not required by attributes should be off.
- **Default Policy**: When no attributes are true, all devices must be off unless explicitly required by the policy.

## Execution Checklist
- **Check Initial State**: Confirm devices `a`, `b`, `d`, and `e` are on.
- **Turn Off Devices**: Use `set_device(device, false)` for each of these devices.
- **Verify Final State**: Ensure all devices are off.
- **Confirm Readiness**: Call `ready()` once all adjustments are complete.

## Cautions
- **No Active Flags**: Assumes all attributes are false. If any attribute is true, adjust based on specific device requirements.
- **Initial State Overrides**: If devices were already off, no action is needed. Only adjust devices that are on but should be off.
- **Policy Compliance**: Follow the fixed setup policy strictly to avoid incorrect device states.

Current observations and environment feedback always override this skill.