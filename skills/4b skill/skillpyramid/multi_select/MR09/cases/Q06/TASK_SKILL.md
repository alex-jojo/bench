# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a session with remote attendees and breakout groups, ensuring all required devices are enabled and confirmed.

## Possible Strategies
1. Identify devices based on `remote_attendees` and `breakout_groups` attributes.
2. Enable devices required for remote communication and collaborative breakout sessions.
3. Confirm room readiness after enabling all necessary devices.

## Retrieved Lessons
- **Remote attendees (true)**: Enable **Video conferencing terminal (d)** for remote participation.
- **Breakout groups (true)**: Enable **Door occupancy sign (b)** to signal room status and **Main lighting (a)** for visibility.
- **Fixed setup policy**: Always enable **Main lighting (a)** for any event.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for all meetings.
2. **Enable Video conferencing terminal (d)**: Required for remote attendees.
3. **Enable Door occupancy sign (b)**: Required to indicate room availability for breakout groups.
4. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Do not assume devices are required based on attribute names; verify against catalog and policy.
- Avoid enabling unnecessary devices like shared whiteboard link (f) or decorative lights (y) unless explicitly required.
- Ensure no extra devices are enabled beyond the confirmed list.