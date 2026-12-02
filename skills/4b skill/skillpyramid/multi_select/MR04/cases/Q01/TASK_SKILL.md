# Room Setup for No Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room to match the policy when all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false, ensuring no devices are on unless required by up to two attributes.

## Possible Strategies
1. Assess the initial device states.
2. Turn off all devices that are on if they are not required by any attribute.
3. Confirm the room is ready by ensuring all required devices are off and no others are on.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Use attributes to determine device states. When all attributes are false, no devices should be on.
- **multi-select-mr04-r20**: Policy enforcement requires devices to be on only if required by up to two attributes. Since none are true, all devices should be off.

## Execution Checklist
1. Check the initial on-list: `a`, `b`, `d`, `e`.
2. For each device in the on-list, turn it off using `set_device(device, false)`.
3. Call `ready()` to confirm the room is ready.

## Cautions
- If all attributes are false, no devices should be on. Verify initial states against this policy.
- Do not turn off devices that are not in the initial on-list unless they are explicitly required by attributes.
- If the initial state already matches the target (all devices off), call `ready()` immediately.

Current observations and environment feedback always override this skill.