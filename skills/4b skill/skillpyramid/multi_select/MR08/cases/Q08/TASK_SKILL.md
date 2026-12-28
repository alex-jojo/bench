# Attribute-to-Device Mapping for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device selection for large meetings based on venue policy and attribute-based requirements.

## Possible Strategies
Use the 'large_meeting' attribute to determine required devices, considering policy constraints and attribute-based mappings.

## Retrieved Lessons
- **attribute-to-device-mapping**: Maps attributes to devices (e.g., large_meeting → main lighting).
- **device-selection-based-on-meeting-attributes**: Ensures devices are enabled only if directly tied to attributes.
- **multi-select-mr08-r07**: Delegates device selection to attribute-based mappings for specific configurations.

## Execution Checklist
1. **Evaluate attributes**: Confirm `large_meeting` is true and other attributes (presentation, remote_attendees, training, breakout_groups) are false.
2. **Enable main lighting (a)**: Required for large meetings per policy and attribute mapping.
3. **Exclude other devices**: Door occupancy sign (b), projector (c), video conferencing terminal (d), lectern amplification (e), shared whiteboard link (f), background music (x), and decorative lights (y) are not required.
4. **Call ready()**: Confirm the on-list contains only `a` after enabling it.

## Cautions
- Do not assume device requirements based on device names; strictly follow attribute-based mappings and policy.
- Ensure no unnecessary devices are enabled (e.g., door occupancy sign, background music).
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.
Current observations and environment feedback always override this skill.