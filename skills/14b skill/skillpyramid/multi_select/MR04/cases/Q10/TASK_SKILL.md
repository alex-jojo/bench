# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for training sessions with remote attendees, breakout groups, and large meetings.

## Possible Strategies
Determine required devices by evaluating attributes (training, remote_attendees, breakout_groups, large_meeting) against device catalog, using retrieved skills focused on similar scenarios.

## Retrieved Lessons
- **multi-select-mr04-r17**: Video conferencing terminal (d) is required for remote_attendees. Shared whiteboard link (f) is required for breakout_groups. Lectern amplification (e) is required for training.
- **multi-select-mr04-r09**: Door occupancy sign (b) is required for large_meeting. Main lighting (a) is always required.

## Execution Checklist
1. Enable **d (Video conferencing terminal)** for remote_attendees=true.
2. Enable **e (Lectern amplification)** for training=true.
3. Enable **f (Shared whiteboard link)** for breakout_groups=true.
4. Enable **b (Door occupancy sign)** for large_meeting=true.
5. Confirm configuration with ready().

## Cautions
Do not assume device requirements based on name alone; always follow policy rules. Verify attribute-device mappings explicitly. Avoid enabling devices not explicitly required by the policy. The door occupancy sign (b) may be required for large_meeting, but evidence from previous episodes is conflicting. Main lighting (a) is always required but not explicitly confirmed in all scenarios.