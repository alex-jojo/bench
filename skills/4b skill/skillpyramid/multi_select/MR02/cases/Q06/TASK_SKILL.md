# Setup Meeting Room for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To identify and enable the required devices for a meeting with remote attendees and breakout groups, based on the venue's fixed setup policy and the five attributes.

## Possible Strategies
1. **Identify devices required for remote_attendees (true)**: Enable the Video Conferencing Terminal (d).
2. **Identify devices required for breakout_groups (true)**: Enable the Shared Whiteboard Link (f).
3. **Apply fixed setup policy**: Enable Main Lighting (a) and Door Occupancy Sign (b) as standard equipment.
4. **Verify no unnecessary devices are enabled**: Exclude devices not tied to the attributes (e.g., Projector, Lectern Amplification, Background Music).

## Retrieved Lessons
- **Remote attendees (true)** require the Video Conferencing Terminal (d) for remote participation (multi-select-mr02-r02, multi-select-mr02-r07).
- **Breakout groups (true)** require the Shared Whiteboard Link (f) for collaboration (multi-select-mr02-r02, multi-select-mr02-r07).
- **Fixed setup policy** mandates Main Lighting (a) and Door Occupancy Sign (b) for all meetings (multi-select-mr02-r03, multi-select-mr02-r07).
- **Presentation (false)** and **training (false)** exclude Projector (c), Lectern Amplification (e), and Background Music (x) (multi-select-mr02-r03, multi-select-mr02-r07).

## Execution Checklist
1. **Enable Main Lighting (a)**: Required by the fixed setup policy.
2. **Enable Door Occupancy Sign (b)**: Required by the fixed setup policy.
3. **Enable Video Conferencing Terminal (d)**: Required for remote attendees.
4. **Enable Shared Whiteboard Link (f)**: Required for breakout groups.
5. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- The venue's fixed setup policy overrides common expectations; always verify device requirements against the five attributes.
- Avoid enabling devices not explicitly tied to the attributes (e.g., Projector, Lectern Amplification, Background Music).
- If the final on-list fails, re-evaluate whether any device was incorrectly enabled or omitted.