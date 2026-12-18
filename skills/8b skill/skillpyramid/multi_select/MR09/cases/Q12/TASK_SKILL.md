# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting room based on session attributes (presentation, training, breakout groups, large meeting) and venue policy.

## Possible Strategies
1. Enable foundational devices for large meetings (`a`, `b`) using `large-meeting-foundational-devices`.
2. Enable projector (`c`) for presentation (`presentation = true`).
3. Enable shared whiteboard link (`f`) for breakout groups (`breakout_groups = true`).
4. Enable lectern amplification (`e`) for presentation and large meeting requirements.
5. Confirm readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Device Configuration for Training with Remote and Breakout Groups**: Requires `d` (video conferencing terminal) for remote attendees, `c` (projector) for presentation, and `f` (shared whiteboard link) for breakout groups. Large meeting defaults (`a`, `b`) are applied.
- **Device Requirements for Training Sessions with Presentations and Remote Attendees**: Requires `c` (projector) for presentation, `d` (video conferencing terminal) for remote attendees, and `e` (lectern amplification) for presentation and large meetings. Excludes `f` (shared whiteboard link) and `x` (background music) as unnecessary.
- **Training with Breakout Groups and No Presentation**: Requires `d` (video conferencing terminal) for breakout groups, even without remote attendees. Excludes `c` (projector) and `f` (shared whiteboard link) as unnecessary.
- **Training with Large Groups and Remote Attendees**: Requires `a` (main lighting), `b` (door occupancy sign), `d` (video conferencing terminal), and `e` (lectern amplification). Excludes `f` (shared whiteboard link) and `c` (projector) as unnecessary.
- **Provisional Device Setup for Training with Remote Attendees and Breakout Groups**: Requires `a` (main lighting), `b` (door occupancy sign), `d` (video conferencing terminal), and `f` (shared whiteboard link). Excludes `c` (projector) and `e` (lectern amplification) as unnecessary.

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings (`large_meeting = true`).
2. **Enable Door Occupancy Sign (b)**: Required for large meetings (`large_meeting = true`).
3. **Enable Projector (c)**: Required for presentation (`presentation = true`).
4. **Enable Lectern Amplification (e)**: Required for presentation (`presentation = true`) and large meetings (`large_meeting = true`).
5. **Enable Shared Whiteboard Link (f)**: Required for breakout groups (`breakout_groups = true`).
6. **Call ready()**: Confirm the room is ready after enabling all required devices.

## Cautions
- Avoid enabling unnecessary devices like `d` (video conferencing terminal) unless remote attendees are present.
- Ensure all required devices are enabled before confirming readiness.
- Do not assume device requirements based solely on attribute names; follow the fixed setup policy strictly.
- If `remote_attendees = true`, enable `d` (video conferencing terminal) for remote participation.
- If `breakout_groups = true`, enable `f` (shared whiteboard link) for collaborative breakout sessions.
- If `presentation = true`, enable `c` (projector) and `e` (lectern amplification) for presentation needs.
- If `large_meeting = true`, enable `a` (main lighting) and `b` (door occupancy sign) as foundational devices.

Current observations and environment feedback always override this skill.