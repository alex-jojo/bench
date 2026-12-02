# Meeting Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Room configuration for bookings with remote attendees (remote_attendees: true) using device catalog switches.

## Possible Strategies
Based on historical data, when remote_attendees is true, devices a, c, and e should be on while x and y should be off. This pattern emerged from multiple episodes where remote_attendees was true, even when other attributes like breakout_groups or training were false.

## Retrieved Lessons
- **multi-select-mr01-r20**: Confirmed that when remote_attendees is true, devices a, c, e should be on while x and y should be off.
- **multi-select-mr01-r07**: Indicates that breakout_groups (not active here) would require additional devices, but this is not applicable in our current configuration.
- **multi-select-mr01-r15**: Shows that remote_attendees=true often correlates with specific device states, even when other attributes are false.

## Execution Checklist
1. Verify current device states:
   - Check if devices a, c, e are on
   - Check if devices x, y are off
2. Adjust devices as needed:
   - If x is on, turn it off
   - If c or e are off, turn them on
3. Confirm all required devices are on and others are off
4. Call `ready()` when the room matches the target configuration

## Cautions
- Device catalog functions are not explicitly defined in retrieved skills
- Policy rules for device requirements are not explicitly documented
- Initial device states may already match target configuration
- Always verify the final state before calling ready()

Current observations and environment feedback always override this skill.