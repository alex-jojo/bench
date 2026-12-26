# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting room based on booking attributes (training, large_meeting) using attribute-to-device rules.

## Possible Strategies
1. Use the `device-enablement-attributes` atomic rule to determine required devices based on the booking profile (training = true, large_meeting = true).
2. Enable each required device exactly once.
3. Confirm readiness with `ready()` after all required devices are enabled.

## Retrieved Lessons
- **device-enablement-attributes**: Enables devices based on specific booking attributes (e.g., `training` → `e`, `large_meeting` → `a` and `b`).
- **multi-select-mr06-r18**: Training sessions require `e` (Lectern amplification) and may include `a`/`b` for large meetings.
- **multi-select-mr06-r19**: Large meetings require `a` (Main lighting) and `b` (Door occupancy sign).

## Execution Checklist
1. **Check attributes**: Confirm `training` = true and `large_meeting` = true.
2. **Enable devices**:
   - Enable `a` (Main lighting) for `large_meeting`.
   - Enable `b` (Door occupancy sign) for `large_meeting`.
   - Enable `e` (Lectern amplification) for `training`.
3. **Verify no extra devices**:
   - Do not enable `c` (Projector) unless `presentation` = true.
   - Do not enable `d` (Video conferencing terminal) unless `remote_attendees` = true.
   - Do not enable `f` (Shared whiteboard link) unless `breakout_groups` = true.
4. **Confirm readiness**:
   - Call `ready()` only when the on-list contains exactly `a`, `b`, and `e`.

## Cautions
- Do not assume device requirements based solely on device names (e.g., `e` is for `training`, not `large_meeting`).
- Verify attribute combinations (e.g., `training` + `large_meeting`) against the `device-enablement-attributes` rules.
- Ensure exactly the required devices are enabled (no more, no less) to avoid failure.
- The `device-enablement-attributes` atomic rule must be followed strictly; do not override its logic.

Current observations and environment feedback always override this skill.