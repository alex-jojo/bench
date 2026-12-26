# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes, specifically when remote attendees are present, ensuring only required devices are on and others are off.

## Possible Strategies
1. Identify devices required by the booking attributes (remote_attendees: true)
2. Turn off devices not required by any attributes
3. Confirm all required devices are on and others are off
4. Call ready() to finalize setup

## Retrieved Lessons
- Remote attendees require devices a and b to be on (from multi-select-mr03-r11)
- Devices not required by attributes (like d, x, y) should be turned off (from multi-select-mr03-r09)
- Initial on-list may already match target state (from device-configuration-and-setup-based-on-booking-attributes)

## Execution Checklist
1. Check current on-list: ["a", "b", "d", "x", "y"]
2. Identify required devices: a, b (remote_attendees: true)
3. Turn off devices not required: d, x, y
4. Verify all required devices are on and others are off
5. Call ready() to confirm setup

## Cautions
- Do not toggle devices that are already in the correct state
- Ensure no device is turned on that is not required by any attribute
- Confirm all devices are correctly configured before calling ready()
- The initial state may already match the target, so avoid unnecessary toggles
- If all switches start correct, the room can succeed with zero process points

Current observations and environment feedback always override this skill.