# Meeting Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices for a meeting with remote attendees based on venue policy and attribute mapping.

## Possible Strategies
1. Map remote_attendees attribute to required devices using the attribute-to-device-mapping framework.
2. Verify device requirements against policy constraints.
3. Confirm room readiness by calling `ready()` after enabling exactly the required devices.

## Retrieved Lessons
- **attribute-to-device-mapping**: Remote attendees require video conferencing terminal (d).
- **device-selection-based-on-meeting-attributes**: Devices are enabled only if directly tied to attributes.
- **multi-select-mr08-r07**: Remote attendees with no presentation or training require minimal setup.

## Execution Checklist
1. **Enable video conferencing terminal (d)**: Required for remote attendees.
2. **Disable all other devices**: Door occupancy sign (b), background music (x), decorative lights (y), main lighting (a), and shared whiteboard link (f) are not required.
3. **Call `ready()`**: Confirm the on-list contains only device `d`.

## Cautions
- Policy excludes untested devices (e.g., door occupancy sign) unless explicitly justified.
- Avoid assuming device requirements based on attribute names alone.
- Ensure the final on-list matches exactly the required devices.