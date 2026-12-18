# Device Requirements for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees using attribute-driven device policies.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement
2. Activate video conferencing terminal (d) for remote participation
3. Verify no additional devices are required based on attribute values

## Retrieved Lessons
- Main lighting (a) is always required for visibility
- Video conferencing terminal (d) is mandatory for remote attendees
- Other devices like projector (c) or whiteboard (f) are not needed when presentation/breakout groups are false
- Door occupancy sign (b) is optional and not required in this configuration

## Execution Checklist
- Enable device `a` (Main lighting) first for baseline illumination
- Enable device `d` (Video conferencing terminal) for remote attendance
- Confirm readiness with `ready()` after enabling required devices
- Verify on-list contains exactly `a` and `d` before final confirmation

## Cautions
- Do not enable projector (c) or whiteboard (f) when presentation is false
- Avoid adding unnecessary devices like background music (x) or decorative lights (y)
- Ensure main lighting (a) is enabled before other devices
- Final check requires exactly two devices in the on-list

Current observations and environment feedback always override this skill.