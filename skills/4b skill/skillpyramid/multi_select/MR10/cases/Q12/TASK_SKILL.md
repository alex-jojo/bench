# Setup Meeting Room for Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for training with presentation and breakout groups, considering large meeting requirements.

## Possible Strategies
1. Identify devices required based on training, presentation, large meeting, and breakout groups attributes.
2. Enable each required device sequentially.
3. Confirm room readiness with `ready()` after enabling all necessary devices.

## Retrieved Lessons
- **Training and Breakout Groups**: Video conferencing terminal (d) is required for breakout groups, even without remote attendees (multi-select-mr10-r07).
- **Presentation and Large Meeting**: Projector (c) and lectern amplification (e) are needed for presentation, while main lighting (a) and door occupancy sign (b) are required for large meetings (multi-select-mr10-r06).
- **Policy Alignment**: Devices are enabled based on up to two attributes; avoid assuming devices are required based on names alone (multi-select-mr10-r07).

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings.
2. **Enable Door Occupancy Sign (b)**: Standard for large-group protocols.
3. **Enable Projector (c)**: Necessary for presentation.
4. **Enable Video Conferencing Terminal (d)**: Required for breakout groups, even without remote attendees.
5. **Enable Lectern Amplification (e)**: Needed for presentation.
6. **Call `ready()`**: Confirm the room is ready with exactly the required devices.

## Cautions
- **Avoid Extra Devices**: Only enable devices directly tied to the attributes (training, presentation, large meeting, breakout groups).
- **Policy Compliance**: The venue's fixed setup policy may differ from intuitive expectations; rely on evidence, not assumptions.
- **Failure Modes**: Including unnecessary devices (e.g., shared whiteboard link, background music) causes task failure. Ensure the on-list contains only required devices.