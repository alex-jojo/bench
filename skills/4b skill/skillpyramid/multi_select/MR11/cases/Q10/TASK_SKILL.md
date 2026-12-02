# Device Setup for Breakout Groups, Presentation, and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room devices according to the booking attributes: breakout groups, presentation, and remote attendees. Ensure all required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the booking attributes (breakout_groups, presentation, remote_attendees).
2. Toggle devices to match the target states based on attribute combinations.
3. Confirm all required devices are on and non-required devices are off.

## Retrieved Lessons
- **Breakout groups (true)**: Devices `a`, `b`, and `f` must be on; `d` and `x` must be off.
- **Presentation (true)**: Devices `a` and `b` are required for presentation.
- **Remote attendees (true)**: Device `b` is required for remote participation.

## Execution Checklist
- **Check device `c`**: Initially on, but not required by any attributes (training is false, large_meeting is false). Turn it off.
- **Check device `d`**: Initially on, but not required by any attributes (breakout_groups is true, but `d` should be off). Turn it off.
- **Confirm devices `a`, `b`, `f`**: Already on, no action needed.
- **Call `ready()`**: Once all required devices are on and others are off.

## Cautions
- Initial device states may vary; verify each device's required status against attributes.
- Avoid over-configuring non-required devices.
- If any device is initially off but should be on, turn it on.
- If any device is initially on but should be off, turn it off.

Current observations and environment feedback always override this skill.