# Attribute-to-Device Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device selection based on meeting attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).

## Possible Strategies
1. Evaluate each attribute's truth value.
2. Map attributes to devices using the fixed setup policy.
3. Ensure no device is left off in a failed episode.

## Retrieved Lessons
- Devices are enabled only if directly tied to attributes.
- Untested devices (e.g., door occupancy sign) are excluded unless policy-specific.
- Fixed setup policies (e.g., always-on lighting) are not assumed unless explicitly stated.

## Execution Checklist
- Check all attributes: presentation, remote_attendees, training, large_meeting, breakout_groups.
- If any attribute is true, enable corresponding devices:
  - presentation (true) → enable projector (c), lectern amplification (e)
  - remote_attendees (true) → enable video conferencing terminal (d)
  - training (true) → enable shared whiteboard link (f) if breakout_groups is true
  - large_meeting (true) → enable main lighting (a)
  - breakout_groups (true) → enable shared whiteboard link (f)
- Disable all other devices (b, x, y) not tied to attributes.
- Confirm the on-list contains exactly the devices required by the attributes.

## Cautions
- Do not assume device requirements based on attribute names.
- Always verify against the fixed setup policy.
- If attributes are false, no devices should be enabled.
- The final on-list must match exactly the required devices; missing or extra devices cause failure.