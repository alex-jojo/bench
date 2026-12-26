# Meeting Room Breakout Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups and presentations, ensuring required devices are enabled and readiness is confirmed.

## Possible Strategies
1. Evaluate attributes (breakout_groups, presentation, remote_attendees, training, large_meeting) against historical device requirements.
2. Enable main lighting (a) as a baseline requirement.
3. Enable shared whiteboard link (f) for breakout groups and presentations.
4. Avoid enabling devices not explicitly required by evidence (e.g., video conferencing terminal (d) without remote_attendees or training).

## Retrieved Lessons
- **multi-select-mr04-r09**: Main lighting (a) is always required. Shared whiteboard (f) may be required for breakout groups and presentations.
- **multi-select-mr04-r01**: Breakout groups and presentations correlate with shared whiteboard (f). Main lighting (a) is baseline. Avoid assuming device requirements based on names.
- **multi-select-mr04-r08**: Video conferencing (d) may be required for training sessions, but not for presentations alone.

## Execution Checklist
1. **Enable main lighting (a)**: Always required regardless of attributes.
2. **Enable shared whiteboard link (f)**: Required when breakout_groups and presentation are both true.
3. **Avoid enabling video conferencing terminal (d)**: Not required when remote_attendees and training are false.
4. **Do not enable door occupancy sign (b), projector (c), or other devices**: No evidence supports their necessity for this configuration.
5. **Confirm readiness**: Call `ready()` after enabling required devices.

## Cautions
- Do not assume device requirements based on attribute names (e.g., "presentation" ≠ "projector").
- Avoid enabling devices not explicitly supported by historical evidence (e.g., d, b, c).
- Ensure exactly one `ready()` call is made at the end to confirm configuration.
- If task failure occurs, review evidence for missing required devices or over-inclusions.

Current observations and environment feedback always override this skill.