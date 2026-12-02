# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for remote attendees by adjusting device states according to booking attributes and policy rules.

## Possible Strategies
1. Identify devices required for remote_attendees (true) based on policy rules.
2. Turn off devices not required by any attributes.
3. Confirm the room is ready using `ready()`.

## Retrieved Lessons
- **room-setup-policy-based-on-booking-attributes**: Devices are required based on at most two attributes. For remote_attendees, devices a, b, d are typically on.
- **multi-select-mr01-r05**: Large_meeting (false) does not override remote_attendees requirements. Devices a, b, d are required for remote attendees.

## Execution Checklist
- Check if devices x and y are on. If they are, turn them off (they are not required by any attributes).
- Confirm no other devices are on unnecessarily.
- Call `ready()` when all required devices are on and others are off.

## Cautions
- Ensure devices x and y are turned off as they are not required by the current booking attributes.
- Verify that devices a, b, d remain on as they are required for remote attendees.
- Current observations and environment feedback always override this skill.