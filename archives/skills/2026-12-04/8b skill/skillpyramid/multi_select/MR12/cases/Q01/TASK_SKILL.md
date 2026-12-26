# Configure Room Devices

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes and initial device states, ensuring required devices are on and others are off when no attributes are active.

## Possible Strategies
1. **Check Attributes**: Confirm all booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are false.
2. **Apply Default Policy**: When no attributes are active, assume a regular meeting setup requiring minimal devices.
3. **Adjust Devices**: Turn off any devices currently on (a, b, d, e) as they are not required for a standard meeting.
4. **Confirm Readiness**: Call `ready()` once all non-essential devices are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Uses booking attributes to determine device requirements. When no attributes are true, default to minimal device states.

## Execution Checklist
- **Verify Attributes**: Confirm `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups` are all false.
- **Check Current Devices**: Identify devices currently on: a, b, d, e.
- **Turn Off Devices**: Use `set_device(device, false)` for a, b, d, e.
- **Call ready()**: Execute `ready()` after all non-essential devices are off.

## Cautions
- **No Attribute Rules**: This strategy assumes no attributes are active, so no specific rules for true attributes apply.
- **Default State**: Assumes a standard meeting requires all devices to be off unless specified by attributes.
- **No Conflicts**: No conflicting attribute combinations to resolve in this scenario.

Current observations and environment feedback always override this skill.