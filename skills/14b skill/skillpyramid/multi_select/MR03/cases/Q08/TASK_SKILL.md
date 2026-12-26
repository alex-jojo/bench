# Large Meeting Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting using a policy-driven rule set that activates devices conditionally based on specific attributes like `large_meeting=true`.

## Possible Strategies
Apply the unified policy from attribute-based-device-activation, focusing on rules for `large_meeting=true` and excluding devices tied to other attributes (presentation, remote_attendees, training, breakout_groups) which are all false in this case.

## Retrieved Lessons
- **attribute-based-device-activation** provides core logic: Main lighting (a) and Door occupancy sign (b) are required for `large_meeting=true`.
- **multi-select-mr03-r10** confirms that `a` (Main lighting) and `b` (Door occupancy sign) are always required for large meetings, while other devices like `c` (Projector) or `d` (Video conferencing terminal) are excluded when their triggering attributes are false.

## Execution Checklist
1. Enable `a` (Main lighting) for general illumination in a large group setting.
2. Enable `b` (Door occupancy sign) to indicate room occupancy for large in-person gatherings.
3. Confirm no other devices are required since:
   - `presentation=false` → exclude `c` (Projector) and `e` (Lectern amplification)
   - `remote_attendees=false` → exclude `d` (Video conferencing terminal)
   - `training=false` and `breakout_groups=false` → exclude `f` (Shared whiteboard link)
   - `x` and `y` are excluded by default
4. Call `ready()` to confirm the room is ready with exactly the required devices.

## Cautions
- Do not assume device requirements based on intuitive names (e.g., "Main lighting" might not be required for small meetings).
- Strictly follow the venue's policy, which may differ from expectations. Verify each device against the policy using the provided reference material.
- Ensure no extra devices are enabled, as this causes task failure.

Current observations and environment feedback always override this skill.