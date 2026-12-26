# Setup Meeting Room for MR10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with `presentation: true`, `remote_attendees: false`, `training: false`, `large_meeting: false`, and `breakout_groups: false`. Ensure required devices are on, others are off, and confirm readiness.

## Possible Strategies
1. **Identify required devices** based on booking attributes and policy rules.
2. **Compare initial device states** with target states.
3. **Adjust switches** as needed, prioritizing devices required by up to two attributes.
4. **Call `ready()`** if no changes are required.

## Retrieved Lessons
- **multi-select-mr10-r12**: Devices `a`, `b`, `c`, `d`, `e` are required when `training` and `presentation` are true. However, since `training` is false in this booking, `c` is not required.
- **multi-select-mr10-r17**: `a` and `d` are required when `presentation` and `remote_attendees` are true. Since `remote_attendees` is false, `a` and `d` are still required by `presentation`.
- **multi-select-mr10-r15**: `a`, `b`, `d`, `e` are required when `training` and `remote_attendees` are true. Since `training` is false, `a`, `b`, `d`, `e` are required by `presentation`.

## Execution Checklist
1. **Check initial device states**: Devices `a`, `b`, `d`, `e` are already on.
2. **Determine required devices**: Based on `presentation: true`, devices `a`, `b`, `d`, `e` are required.
3. **Verify no changes needed**: Initial state matches target state.
4. **Call `ready()`**: No adjustments required. The room is already ready.

## Cautions
- Assumes device catalog aligns with attributes; verify device functions match booking requirements.
- If `training` were true, additional devices (e.g., `c`) might be required.
- If `large_meeting` or `breakout_groups` were true, more devices might be needed.
- Always confirm with `ready()` if the initial state matches the target.