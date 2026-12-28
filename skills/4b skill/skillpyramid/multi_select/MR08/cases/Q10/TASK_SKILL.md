# Meeting Room Device Selection for Training with Remote Attendees, Large Meeting, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and enable devices for a training session with remote attendees, large meeting, and breakout groups based on attribute-based mapping.

## Possible Strategies
1. Map attributes to device requirements using the attribute-to-device-mapping framework.
2. Enable devices required by the attributes: large_meeting, remote_attendees, and training with breakout_groups.
3. Confirm room readiness by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **attribute-to-device-mapping**: Enables devices based on attributes (e.g., large_meeting → main lighting (a), remote_attendees → video conferencing terminal (d), training with breakout_groups → shared whiteboard link (f)).
- **device-selection-based-on-meeting-attributes**: Ensures only devices directly tied to attributes are enabled.
- **multi-select-mr08-r07**: Confirms devices are enabled only if explicitly tied to attributes.

## Execution Checklist
1. **Enable main lighting (a)**: Required for large_meeting.
2. **Enable video conferencing terminal (d)**: Required for remote_attendees.
3. **Enable shared whiteboard link (f)**: Required for training with breakout_groups.
4. **Call `ready()`**: Confirm the on-list contains exactly the required devices.

## Cautions
- Do not enable untested devices (e.g., door occupancy sign (b), background music (x), decorative lights (y)) unless explicitly justified by policy.
- Verify device functionality with environment feedback if uncertain.
- Ensure each device is enabled only once and no extras are added.