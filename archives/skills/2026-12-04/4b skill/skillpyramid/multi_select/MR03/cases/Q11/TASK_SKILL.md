# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with breakout groups, large meeting, presentation, remote attendees, and training. Ensure required devices are on and others are off.

## Possible Strategies
1. Map booking attributes to device requirements (e.g., breakout groups → whiteboard, large meeting → video conferencing).
2. Check each device against up to two relevant attributes.
3. Turn devices on/off as needed, then call ready().

## Retrieved Lessons
- Use attributes to determine device states (breakout_groups, large_meeting, presentation, remote_attendees, training).
- Prioritize devices required for remote attendees and presentations.
- Adjust devices based on group size and session type.

## Execution Checklist
1. **Turn off device y** if it is on (required by breakout_groups being true).
2. **Turn off device x** if it is on (not required by any attribute).
3. **Check device a**: Required by presentation, remote_attendees, and large_meeting → turn on if not already on.
4. **Check device b**: Required by presentation, remote_attendees, large_meeting, and training → turn on if not already on.
5. **Check device c**: Required by training and breakout_groups → turn on if not already on.
6. **Check device d**: Required by large_meeting and presentation → turn on if not already on.
7. **Check device e**: Required by large_meeting and presentation → turn on if not already on.
8. **Check device f**: Required by training and breakout_groups → turn on if not already on.
9. Call `ready()` when all devices are correctly configured.

## Cautions
- If initial devices (x, y) are already correct, no action is needed.
- Avoid turning off devices that are required by multiple attributes.
- Always call `ready()` only once when the room is confirmed ready.
Current observations and environment feedback always override this skill.