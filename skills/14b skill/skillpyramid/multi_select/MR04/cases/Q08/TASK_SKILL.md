# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large in-person meeting with no remote attendees, training, or presentations.

## Possible Strategies
1. Enable Main lighting (a) as a baseline requirement for all sessions
2. Enable Door occupancy sign (b) specifically for large meetings
3. Avoid enabling devices not explicitly required by the profile attributes

## Retrieved Lessons
- From multi-select-mr04-r09: Door occupancy sign (b) is required for large meetings, and main lighting (a) is always required.
- From multi-select-mr04-r11: Main lighting (a) and Door occupancy sign (b) are required for large meetings, while video conferencing (d) is not needed when remote_attendees is false.
- From multi-select-mr04-r01: Main lighting (a) is a baseline requirement, and device requirements should not be assumed based on names (e.g., no projector needed without presentation).

## Execution Checklist
1. Enable device 'a' (Main lighting) first - required for all sessions
2. Enable device 'b' (Door occupancy sign) second - required for large meetings
3. Do not enable any other devices (c, d, e, f, x, y) as they are not required for this profile
4. After enabling both required devices, call ready() to confirm

## Cautions
- Never assume devices are required based on their names (e.g., no video conferencing needed without remote attendees)
- Ensure no extra devices are enabled beyond 'a' and 'b' as they will cause failure
- Verify that the final on-list contains exactly two devices: ['a', 'b']

Current observations and environment feedback always override this skill.