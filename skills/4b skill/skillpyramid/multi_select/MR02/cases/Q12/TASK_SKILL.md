# Setup Meeting Room Based on Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for Meeting Rooms. Determine and enable devices based on attributes: breakout groups, large meeting, presentation, and training.

## Possible Strategies
Evaluate each device against the provided attributes (presentation, training, large_meeting, breakout_groups) to determine necessity. Enable devices based on up to two attributes.

## Retrieved Lessons
- **Projector (c)** is required for presentation and training.
- **Shared whiteboard link (f)** is required for breakout groups.
- **Main lighting (a)** and **Door occupancy sign (b)** are required for large meetings, even if not explicitly tied to an attribute.
- **Lectern amplification (e)** is not required for presentation in this context.
- **Video conferencing terminal (d)** is not needed as remote_attendees is false.
- **Background music (x)** and **Decorative lights (y)** are not required.

## Execution Checklist
1. **Enable Projector (c)**: Required for presentation and training.
2. **Enable Shared whiteboard link (f)**: Required for breakout groups.
3. **Enable Main lighting (a)**: Required for large meetings.
4. **Enable Door occupancy sign (b)**: Required for large meetings.
5. **Call ready()**: Confirm the room is ready with exactly the required devices.

## Cautions
- Do not assume device requirements based on names alone. Always verify against the provided attributes and policy.
- Ensure no extra devices are enabled beyond the required ones to avoid failure.
- The policy allows for device requirements based on up to two attributes, so cross-verify each device's necessity.