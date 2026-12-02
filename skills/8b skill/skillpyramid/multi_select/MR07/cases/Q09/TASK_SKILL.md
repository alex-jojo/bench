# Room Configuration for Training & Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for bookings with training and large_meeting attributes, ensuring required devices are on and others are off based on policy.

## Possible Strategies
1. Activate training-specific devices (f) and large_meeting-specific devices (d)
2. Deactivate non-required devices (y)
3. Maintain existing devices (c, e) unless policy requires changes

## Retrieved Lessons
- Training requires device f to be on (already active)
- Large meetings require device d to be on (not currently active)
- Device y should be off for non-presentation scenarios (not required here)
- Devices c and e are always on regardless of attributes (already active)

## Execution Checklist
- Check if device d is on: If not, set_device("d", true)
- Check if device y is off: If on, set_device("y", false)
- Verify all required devices (d, f) are on
- Confirm non-required devices (a, b, y) are off
- Call ready() when all conditions are met

## Cautions
- Avoid turning on breakout group devices (a/b) since breakout_groups is false
- Do not alter devices c and e as they are always required
- Verify device d is explicitly turned on for large_meeting
- Ensure device y is off even if initially on

Current observations and environment feedback always override this skill.