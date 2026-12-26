# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large meeting (large_meeting=true) with no presentation, remote attendees, training, or breakout groups.

## Possible Strategies
1. Enable `a` (Main lighting) as a baseline requirement for all meetings.
2. Enable `b` (Door occupancy sign) when large_meeting is true.
3. Exclude devices not explicitly required by the policy (e.g., video conferencing, projectors, whiteboards).

## Retrieved Lessons
- From multi-select-mr08-r02: Door occupancy sign (b) is required for large meetings. Main lighting (a) is always required.
- From multi-select-mr08-r11: Main lighting (a) is universally required. Door occupancy sign (b) is required when remote_attendees is false.
- From multi-select-mr08-r08: Main lighting (a) is required for presentations, but this is not applicable here as presentation is false.

## Execution Checklist
1. Enable `a` (Main lighting) first. This is a baseline requirement for all meetings.
2. Enable `b` (Door occupancy sign) second. Required for large meetings with in-person attendance.
3. Do not enable `c` (Projector), `d` (Video conferencing terminal), `e` (Lectern amplification), `f` (Shared whiteboard link), `x` (Background music), or `y` (Decorative lights). These are not required for large meetings without presentations, remote attendees, or breakout groups.
4. After enabling `a` and `b`, confirm readiness with the `ready()` command.

## Cautions
- Do not assume devices are required based on their names (e.g., "video conferencing" is not needed here).
- Verify against historical records: enabling unnecessary devices (like d or e) may cause task failure even if individually rewarded.
- Avoid enabling devices for attributes not explicitly stated in the request (e.g., no training means no lectern amplification).

Current observations and environment feedback always override this skill.