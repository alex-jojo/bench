---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Main lighting (a)**: Required if `large_meeting=true`
- **Door occupancy sign (b)**: Required if `large_meeting=true` or `training=true` or `remote_attendees=false`
- **Projector (c)**: Required if `presentation=true` and `training=false`
- **Lectern amplification (e)**: Required if `presentation=true` and `large_meeting=true` or `training=true` and `breakout_groups=true`
- **Video conferencing terminal (d)**: Required if `remote_attendees=true` or `training=true`
- **Shared whiteboard link (f)**: Required if `breakout_groups=true` or `training=true`
- **Background music (x)**: Required if `large_meeting=true` and `remote_attendees=true`
- **Decorative lights (y)**: Required if `presentation=true` or `breakout_groups=true`

Always check all five attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) before enabling any device. Prioritize 'never required' rules over conditional enables.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify attributes: `remote_attendees`, `training`, `presentation`, `large_meeting`, and `breakout_groups` in that order.
2. Enable devices strictly according to applicability rules: enable `d` (Video conferencing terminal) first if `remote_attendees=true` or `training=true`, then `c`/`e` (Projector/Lectern) if `presentation=true` and `training=false`/`breakout_groups=true`, followed by `b`/`a` (Door occupancy/Main lighting) if `large_meeting=true` or `training=true`, then `f` (Shared whiteboard) if `breakout_groups=true` or `training=true`, and `x` (Background music) if `large_meeting=true` and `remote_attendees=true`.
3. Confirm with `ready()` only after all required devices are enabled and no unnecessary devices are on. Cross-check enabled devices against attribute conditions; disable any mismatches before final confirmation.
