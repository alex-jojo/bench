# Meeting Room Device Setup for Training with Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Plan and enable devices for a training session in a large meeting, ensuring compliance with the venue's fixed setup policy and attribute-based requirements.

## Possible Strategies
1. **Attribute Analysis**: Evaluate the meeting attributes (training: true, large_meeting: true, remote_attendees: false, breakout_groups: false, presentation: false) to determine required devices.
2. **Device Mapping**: Use the attribute-to-device-mapping framework to identify devices tied to the attributes.
3. **Policy Compliance**: Ensure only devices directly required by attributes are enabled, excluding untested or policy-agnostic devices.

## Retrieved Lessons
- **attribute-to-device-mapping**: Maps attributes to devices (e.g., large_meeting → main lighting (a), training with breakout_groups → shared whiteboard link (f)).
- **device-selection-based-on-meeting-attributes**: Ensures devices are enabled only if directly tied to attributes.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large_meeting (true).
2. **Verify No Extra Devices**: Ensure no untested devices (e.g., door occupancy sign (b), background music (x), decorative lights (y)) are enabled.
3. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Do not assume devices are required based on names alone. Verify against policy and attributes.
- If breakout_groups were true, shared whiteboard link (f) would be required. Since it is false, f is excluded.
- Only enable devices explicitly tied to attributes (e.g., large_meeting → a).