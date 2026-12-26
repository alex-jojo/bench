# Meeting Room Device Setup for Training with Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable devices based on booking attributes for training sessions with breakout groups, remote attendees, and large meetings using atomic attribute-to-device rules.

## Possible Strategies
Use the `device-enablement-attributes` atomic rules to enable devices based on the following attribute-to-device mappings:
- `training` = true → enable `e` (Lectern amplification)
- `breakout_groups` = true → enable `f` (Shared whiteboard link)
- `remote_attendees` = true → enable `d` (Video conferencing terminal)
- `large_meeting` = true → enable `a` (Main lighting) and `b` (Door occupancy sign)
- `presentation` = false → do not enable `c` (Projector)

## Retrieved Lessons
- The `device-enablement-attributes` skill provides a reusable mapping between booking attributes and required devices (e.g., `training` → `e`, `breakout_groups` → `f`, `large_meeting` → `a` and `b`, `remote_attendees` → `d`).
- The `multi-select-mr06-r18` skill confirms that training sessions require `e` and `f` when breakout groups are enabled, while `a` and `b` are required for large meetings.
- The `multi-select-mr06-r16` skill reinforces that `f` is required for breakout groups and `e` for training, but only when both attributes are true.

## Execution Checklist
1. Enable `a` (Main lighting) and `b` (Door occupancy sign) because `large_meeting` is true.
2. Enable `d` (Video conferencing terminal) because `remote_attendees` is true.
3. Enable `e` (Lectern amplification) because `training` is true.
4. Enable `f` (Shared whiteboard link) because `breakout_groups` is true.
5. Do not enable `c` (Projector) because `presentation` is false.
6. Confirm the on-list contains exactly `["a", "b", "d", "e", "f"]`.
7. Call `ready()` to finalize the setup.

## Cautions
- Do not assume device requirements based on names alone (e.g., `f` is for shared whiteboard links, not decorative lighting).
- Avoid enabling unnecessary devices like `c` (Projector) when `presentation` is false.
- Ensure the final on-list matches the required set exactly to avoid failure.
- Each device must be enabled only once, as repeated enables consume turns without reward.

Current observations and environment feedback always override this skill.