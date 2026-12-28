# Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting based on the provided attributes, ensuring all required devices are enabled and the room is confirmed ready.

## Possible Strategies
1. **Identify devices required for large group management** using the `large_meeting` attribute.
2. **Enable devices** that align with the fixed setup policy and explicitly required by the attributes.
3. **Confirm room readiness** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Large meeting (true)**: Requires **a (Main lighting)** and **d (Video conferencing terminal)** for lighting and remote attendance.
- **Door occupancy sign (b)**: Included in the fixed setup policy for large meetings, even if not explicitly tied to attributes.
- **Shared whiteboard link (f)**: Not required in this scenario due to `breakout_groups` being false and no presentation/training.

## Execution Checklist
- **Enable Main lighting (a)**: Required for general use in large meetings.
- **Enable Door occupancy sign (b)**: Part of the fixed setup policy for large meetings.
- **Enable Video conferencing terminal (d)**: Required for remote attendance (though `remote_attendees` is false, it’s included per policy).
- **Call ready()**: Confirm the room is ready after enabling all required devices.

## Cautions
- **Avoid assuming device names correlate directly with attributes**: Verify via policy and catalog.
- **Fixed setup policy**: Some devices (e.g., b) may be required regardless of attributes.
- **Double-check attributes**: Ensure no required devices are omitted due to conflicting facts.