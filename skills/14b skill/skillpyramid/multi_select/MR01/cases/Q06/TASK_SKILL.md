# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and remote attendees by enabling required devices based on attribute-driven rules.

## Possible Strategies
Evaluate each device against the meeting attributes (breakout_groups: true, remote_attendees: true) using policy rules derived from historical records. Enable required devices sequentially and confirm readiness with the exact required set.

## Retrieved Lessons
- **device-configuration-logic**: Evaluates device requirements based on meeting attributes (remote_attendees → video conferencing terminal; breakout_groups → shared whiteboard link and door occupancy sign).
- **multi-select-mr01-r17**: Confirms video conferencing terminal (d) is required for remote_attendees, shared whiteboard link (f) for breakout_groups, and door occupancy sign (b) for breakout_groups.
- **multi-select-mr01-r06**: Indicates door occupancy sign (b) is required for breakout_groups regardless of large_meeting status.

## Execution Checklist
1. **Enable `d` (Video conferencing terminal)** for remote_attendees = true.
2. **Enable `f` (Shared whiteboard link)** for breakout_groups = true.
3. **Enable `b` (Door occupancy sign)** for breakout_groups = true.
4. Confirm readiness only when the on-list contains exactly `["b", "d", "f"]`.

## Cautions
- Do not assume device requirements based on name alone (e.g., "main lighting" may not be required unless explicitly triggered).
- Avoid enabling devices not explicitly required by the policy (e.g., `a`, `e`, `x`, `y` are not needed here).
- Verify attribute interpretation (e.g., `large_meeting` is false in this case, so devices dependent on it are excluded).

Current observations and environment feedback always override this skill.