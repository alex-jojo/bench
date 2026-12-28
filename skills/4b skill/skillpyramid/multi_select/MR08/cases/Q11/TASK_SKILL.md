# Meeting Room Device Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select and enable devices for a meeting with training, presentation, remote attendees, large meeting, and breakout groups.

## Possible Strategies
Map attributes to devices using the attribute-to-device-mapping framework. Enable devices required by up to two attributes, excluding untested or policy-ignored devices.

## Retrieved Lessons
- **attribute-to-device-mapping**: Enables projector (c) for presentation, video conferencing terminal (d) for remote attendees, shared whiteboard link (f) for training with breakout groups, main lighting (a) for large meetings, and lectern amplification (e) for presentations.
- **device-selection-based-on-meeting-attributes**: Validates device lists against attributes, excluding untested devices like door occupancy sign (b), background music (x), and decorative lights (y).
- **multi-select-mr08-r05**: Confirms shared whiteboard link (f) is required for training with breakout groups.

## Execution Checklist
1. **Enable projector (c)**: Required for presentation (true).
2. **Enable lectern amplification (e)**: Required for presentation (true).
3. **Enable video conferencing terminal (d)**: Required for remote attendees (true).
4. **Enable shared whiteboard link (f)**: Required for training (true) with breakout groups (true).
5. **Enable main lighting (a)**: Required for large meeting (true).
6. Call `ready()` after all devices are enabled.

## Cautions
- Only enable devices directly tied to attributes (e.g., avoid door occupancy sign (b) unless policy-specific).
- Ensure the final on-list contains exactly the devices required by the attributes.
- Do not assume device requirements based on names alone; verify against the five attributes and historical policies.