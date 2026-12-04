# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with remote attendees according to fixed venue policy, ensuring required devices are on and others are off

## Possible Strategies
1. Identify devices that should be on/off based on remote_attendees=true and other booking attributes
2. Adjust devices one at a time using set_device
3. Confirm final state matches policy before calling ready()

## Retrieved Lessons
- From multi-select-mr04-r16: When remote_attendees=true, devices a, b, c, d should be on and x should be off
- From multi-select-mr04-r05: When remote_attendees=true, devices d, e, f should be on and c should be off (but only when breakout_groups=true)
- From multi-select-mr04-r04: Breakout group handling patterns for remote attendees (but breakout_groups=false in this case)

## Execution Checklist
1. Verify current on-list: ["a", "b", "d", "x", "y"]
2. Turn off device x using set_device("x", false)
3. Turn off device y using set_device("y", false)
4. Confirm devices a, b, d remain on (no action needed if already on)
5. Ensure no other devices are unexpectedly on
6. Call ready() when all required devices are on and others are off

## Cautions
- Only apply to bookings with remote_attendees=true
- Do not assume device requirements from other attributes (presentation, training, etc.)
- If breakout_groups were true, additional devices (d, e, f) would need to be on
- Avoid turning off devices that are required for other attributes not present in this booking

Current observations and environment feedback always override this skill.