---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Required Devices
- **a (Main lighting)**: Required if `large_meeting=true` OR `training=true` (R02, R07, R09, R10, R12, R14, R18). Confirmed in all positive episodes with training or large_meeting.
- **b (Door occupancy sign)**: Required if `large_meeting=true` OR `training=true` (R02, R07, R09, R10, R12, R18). Always enabled in training sessions regardless of other attributes.
- **c (Projector)**: Required if `presentation=true` (R02, R04, R09, R14). Not required in R05, R07, R12 where `presentation=false`.
- **d (Video conferencing terminal)**: Required if `remote_attendees=true` (R02, R04, R05, R09, R18). Not required when `remote_attendees=false` (R15, R17).
- **f (Shared whiteboard link)**: Required if `breakout_groups=true` (R07, R10, R12). Not required when `breakout_groups=false` (R01, R15).

### Unresolved/Conditional
- **e (Lectern amplification)**: Required if `presentation=true` OR `remote_attendees=true` (R02, R18), but no reward in R14 (presentation=true, remote_attendees=false) and no reward in R15 (presentation=true, remote_attendees=true). Conflicting evidence.

### Excluded Devices
- **x (Background music)** and **y (Decorative lights)**: Never required in any observed scenario (R01, R08, R11, R19, R20). Enabling them caused task failure.

## Action Rules
1. Always enable `a` and `b` if `training=true` or `large_meeting=true`.
2. Enable `c` only if `presentation=true`.
3. Enable `d` only if `remote_attendees=true`.
4. Enable `f` only if `breakout_groups=true`.
5. Do not enable `x` or `y` under any conditions.
6. For `e`, enable if `presentation=true` OR `remote_attendees=true`, but note conflicting evidence (R14, R15).