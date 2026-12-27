# Setup Meeting Room with Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a session with breakout groups and presentation requirements, ensuring all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Apply fixed policies**: Always enable the door occupancy sign (b) as per venue rules.
2. **Map attributes to devices**: 
   - Presentation (true) → Projector (c)
   - Breakout groups (true) → Shared whiteboard link (f)
3. **Validate against historical records**: Ensure no unnecessary devices are enabled.

## Retrieved Lessons
- **Fixed policy**: Door occupancy sign (b) is always required.
- **Presentation requirement**: Projector (c) is needed for presentations.
- **Breakout groups**: Shared whiteboard link (f) supports collaborative work in smaller groups.

## Execution Checklist
1. **Enable door occupancy sign (b)**: Required by fixed policy for all meetings.
2. **Enable projector (c)**: Required for presentation (true) as per attribute mapping.
3. **Enable shared whiteboard link (f)**: Required for breakout groups (true) to support collaboration.
4. **Call `ready()`**: Confirm the room is ready after enabling all required devices.

## Cautions
- **Do not assume device requirements based on attribute names**. Verify against fixed policies and historical records.
- **Avoid enabling unnecessary devices**: For example, main lighting (a) is not required if large_meeting is false.
- **Check for conflicts**: Ensure no device is enabled unnecessarily (e.g., video conferencing terminal (d) is not needed if remote_attendees is false).

Current observations and environment feedback always override this skill.