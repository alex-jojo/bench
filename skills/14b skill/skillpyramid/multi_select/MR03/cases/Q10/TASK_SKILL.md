# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices in a meeting room according to a fixed setup policy that maps attributes (training, remote_attendees, breakout_groups, large_meeting, presentation) to device requirements.

## Possible Strategies
Use the attribute-based policy to evaluate each device independently against the booking's attributes. Enable required devices sequentially and confirm readiness.

## Retrieved Lessons
- **attribute-based-device-activation**: Provides the unified policy for mapping attributes to device requirements. Main lighting (a) is required for large meetings. Video conferencing terminal (d) is needed for remote attendees. Shared whiteboard link (f) is required for breakout groups.
- **multi-select-mr03-r04**: Confirmed success with devices a, b, d, e, f under conditions: training=true, large_meeting=true, breakout_groups=true.

## Execution Checklist
1. Enable `a` (Main lighting) because `large_meeting=true`.
2. Enable `b` (Door occupancy sign) because `large_meeting=true` and `remote_attendees=true`.
3. Skip `c` (Projector) because `presentation=false`.
4. Enable `d` (Video conferencing terminal) because `remote_attendees=true`.
5. Enable `e` (Lectern amplification) because `training=true`.
6. Enable `f` (Shared whiteboard link) because `breakout_groups=true`.
7. Skip `x` (Background music) and `y` (Decorative lights) as they are excluded by default.
8. Confirm readiness with `ready()` after all required devices are enabled.

## Cautions
- Do not assume device requirements based solely on matching attribute names (e.g., "video conferencing" does not automatically imply remote attendees).
- Follow the fixed setup policy strictly even if it contradicts intuitive expectations (e.g., `d` is required for remote attendees regardless of breakout groups).
- Each device must be evaluated independently against the policy. Extra devices (e.g., `c` for projector) will cause failure.

Current observations and environment feedback always override this skill.