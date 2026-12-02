# Setup Meeting Room for MR07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes. Since all attributes are false, no devices should be on. Turn off all currently on devices and confirm readiness.

## Possible Strategies
1. Identify devices that need to be turned off based on booking attributes.
2. Set each device to off if it is currently on.
3. Call ready() when all devices are off.

## Retrieved Lessons
- All attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, so no devices should be on.
- The initial on-list includes devices a, b, d, e, which must be turned off.
- The policy requires devices to be on or off based on attributes; since all are false, all devices must be off.

## Execution Checklist
1. Check the current on-list: a, b, d, e.
2. For each device in the on-list:
   - Call `set_device(device, false)` to turn it off.
3. After all devices are off, call `ready()` to confirm the room is ready.

## Cautions
- Ensure no devices are left on. Confirm all devices are off before calling ready.
- If any device is already off, do not attempt to turn it off again.
- The final state must match the target (all devices off) for task_success to be graded correctly.