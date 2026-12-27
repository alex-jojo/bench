# Setup for Training with Large Group and Breakout Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for training meetings with large groups and breakout sessions, ensuring all required equipment is enabled and confirmed.

## Possible Strategies
1. **Apply fixed setup policy**: Always enable the door occupancy sign (b).
2. **Map attributes to devices**:
   - Training → Lectern amplification (e)
   - Large meeting → Main lighting (a)
   - Presentation → Projector (c)
   - Breakout groups → Shared whiteboard link (f)
3. **Exclude unnecessary devices** unless explicitly required by attributes.

## Retrieved Lessons
- **device-assignment-by-attributes**: Fixed policies and attribute-based rules define required devices.
- **multi-select-mr04-r05**: Training with large group and breakout groups requires a, b, d, e, f. However, remote_attendees is false, so video conferencing terminal (d) is excluded.
- **multi-select-mr04-r11**: Large in-person presentation requires a, c, e, and possibly b.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings.
2. **Enable Door occupancy sign (b)**: Fixed policy requirement.
3. **Enable Projector (c)**: Required for presentation.
4. **Enable Lectern amplification (e)**: Required for training sessions.
5. **Enable Shared whiteboard link (f)**: Required for breakout groups.
6. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Policy may differ from expectations; verify device requirements against fixed setup rules.
- Avoid enabling devices not explicitly tied to attributes (e.g., video conferencing terminal for breakout groups when remote_attendees is false).
- Ensure no extra devices are enabled beyond the required list.