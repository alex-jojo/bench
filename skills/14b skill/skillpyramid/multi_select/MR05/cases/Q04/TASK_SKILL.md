# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for meetings with breakout groups, presentations, and remote attendees based on venue-specific policies and historical data.

## Possible Strategies
1. Identify attributes from the booking profile (presentation, remote_attendees, breakout_groups).
2. Map attributes to required devices using policy patterns from historical records.
3. Enable devices sequentially without duplication.
4. Confirm readiness with final device list.

## Retrieved Lessons
- **multi-select-mr05-r12**: Emphasizes that remote attendees require video conferencing terminal (d), and presentations require projector (c). However, training-specific devices (e) are not needed when training is false.
- **multi-select-mr05-r16**: Highlights that breakout groups require shared whiteboard link (f), presentations require projector (c), and remote attendees require video conferencing terminal (d). Large_meeting is not required here, so core lighting/occupancy (a, b) are excluded.
- **multi-select-mr05-r06**: Confirms that video conferencing (d) is required for remote_attendees and projector (c) for presentation, but not for breakout_groups unless explicitly required.

## Execution Checklist
1. **Enable Projector (c)**: Required for presentation (presentation = true).
2. **Enable Video Conferencing Terminal (d)**: Required for remote_attendees (remote_attendees = true).
3. **Enable Shared Whiteboard Link (f)**: Required for breakout_groups (breakout_groups = true).
4. **Confirm Readiness**: After enabling c, d, and f, call ready() to confirm the room is ready.

## Cautions
- Do not assume device requirements based solely on device names; strictly follow attribute-device mappings from policy and historical data.
- Avoid enabling devices not explicitly required by the booking profile (e.g., a, b, e, x, y).
- Ensure the final on-list contains exactly the required devices (c, d, f) with no additions or omissions.

Current observations and environment feedback always override this skill.