# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup based on booking attributes for a meeting with breakout groups and remote attendees.

## Possible Strategies
1. Identify devices required for remote attendees (video conferencing terminal).
2. Identify devices required for breakout groups (shared whiteboard link).
3. Enable fixed devices (door occupancy sign) as per venue policy.
4. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.
- **Remote Attendees**: Requires `d (Video conferencing terminal)`.
- **Breakout Groups**: Requires `f (Shared whiteboard link)`.

## Execution Checklist
1. **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
2. **Enable Shared Whiteboard Link (f)**: Required for breakout groups.
3. **Enable Door Occupancy Sign (b)**: Fixed setup policy mandates this device.
4. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Avoid enabling devices not directly tied to breakout groups or remote attendees.
- Ensure no extra devices are enabled beyond the required ones.
- The fixed setup policy (b) is always enabled, but verify it aligns with the booking attributes.

Current observations and environment feedback always override this skill.