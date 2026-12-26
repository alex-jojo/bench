# Meeting Room Setup for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a presentation session based on the fixed setup policy, ensuring required devices are on and others are off.

## Possible Strategies
Evaluate booking attributes to determine required device states. Adjust devices one at a time using `set_device()`, then confirm readiness with `ready()` when all target states are achieved.

## Retrieved Lessons
- **multi-select-mr08-r13**: Breakout group handling logic (device f is on when breakout_groups is true, but this is false here).
- **multi-select-mr08-r20**: Reuse of device state determination for breakout groups (not applicable here).
- **multi-select-mr08-r05**: Device f control for presentations (device f is off when breakout_groups is false).

## Execution Checklist
1. Confirm booking attributes: `presentation: true`, `remote_attendees: false`, `training: false`, `large_meeting: false`, `breakout_groups: false`.
2. Check current on-list: `["a", "b", "d", "e"]`.
3. Verify device states based on policy:
   - Devices a, b, d, e are on (required for presentation).
   - Device f must be off (since `breakout_groups: false`).
   - No other attributes require changes (e.g., `training`, `large_meeting`, `remote_attendees` are false).
4. Ensure no other devices are on (e.g., c, x, y).
5. Call `ready()` if all target states are already met.

## Cautions
- Device-specific policy rules are not explicitly defined; rely on inferred attribute-device relationships.
- Avoid overwriting devices that start in the correct state unless verification confirms a discrepancy.
- If `breakout_groups` were true, device f would need to be on, but it is false here.

Current observations and environment feedback always override this skill.