# Breakout Groups Room Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for bookings with breakout groups and remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Apply breakout_groups-specific rules to ensure device f is on.
2. Evaluate remote_attendees attribute to determine device states.
3. Deactivate non-required devices based on current booking attributes.

## Retrieved Lessons
- breakout-groups-device-f-on: Ensures device f is on when breakout_groups is true
- multi-select-mr08-r16: Manages remote attendees and breakout groups by turning on specific devices and turning off others
- multi-select-mr08-r01: Adjusts devices d and x based on observed patterns when breakout groups are active

## Execution Checklist
1. Check if breakout_groups is true in the booking attributes
   - If true, ensure device f is on using set_device("f", true)
2. Check if remote_attendees is true in the booking attributes
   - If true, ensure devices required for remote sessions are on and non-required devices are off
3. Verify current on-list contains only required devices:
   - Device f must be on (for breakout groups)
   - Device x must be off (when not needed for remote sessions)
4. Confirm all required devices are on and others are off using ready()

## Cautions
- Requires full visibility of the device catalog to ensure proper configuration
- May need additional rules for remote_attendees when presentation is false
- Assumes single-policy enforcement for device states based on booking attributes

Current observations and environment feedback always override this skill.