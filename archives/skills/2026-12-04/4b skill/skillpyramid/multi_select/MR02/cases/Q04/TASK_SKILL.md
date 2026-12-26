# Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a meeting with breakout groups and remote attendees based on the booking attributes.

## Possible Strategies
- Identify devices required by the booking attributes (breakout_groups, remote_attendees, presentation).
- Adjust device states according to the fixed policy: devices are on if required by at most two attributes, off otherwise.
- Ensure all required devices are on and others are off.

## Retrieved Lessons
- **Breakout_groups (true)**: Devices `e` and `f` must be off.
- **Remote_attendees (true)**: Devices `a` and `b` must be on.
- **Presentation (true)**: No direct device requirements, but may influence combinations with other attributes.

## Execution Checklist
- Check the state of device `e`: if it is on, turn it off (required by breakout_groups policy).
- Confirm that devices `a`, `b`, and `d` are on (required by remote_attendees and breakout_groups combinations).
- Ensure device `f` is off (required by breakout_groups policy).
- Call `ready()` when all required devices are on and others are off.

## Cautions
- Only adjust devices explicitly required by the policy.
- Do not assume devices are always on or off unless explicitly stated in the policy.
- Verify that the final state matches the target configuration defined by the policy.