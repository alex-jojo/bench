---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Always Required
- **a (Main lighting):** Required in all cases.

### Required Based on Attributes
- **b (Door occupancy sign):** Required if `large_meeting=true` or `training=true`.
- **c (Projector):** Required if `presentation=true`.
- **d (Video conferencing terminal):** Required if `remote_attendees=true`.
- **e (Lectern amplification):** Required if `large_meeting=true` **and** (`breakout_groups=true` or `training=true`).
- **f (Shared whiteboard link):** Required if `breakout_groups=true`.

### Excluded
- **x (Background music):** Never required.
- **y (Decorative lights):** Never required.

## Key Observations

- **Device 'a'** is always required (R02, R03, R04, R05, R06, R08, R14, R17, R18).
- **Device 'b'** is required for `large_meeting=true` (R02, R06, R08, R14, R18) and `training=true` (R03, R06).
- **Device 'c'** is required for `presentation=true` (R03, R04, R05, R12, R17).
- **Device 'd'** is required for `remote_attendees=true` (R02, R04, R05, R14, R17).
- **Device 'e'** is required when `large_meeting=true` and (`breakout_groups=true` or `training=true`) (R06, R08, R14, R18).
- **Device 'f'** is required for `breakout_groups=true` (R02, R14).
- **Devices 'x' and 'y'** are excluded in all observed cases (R02, R03, R04, R05, R06, R08, R12, R14, R17, R18, R19, R20).

## Conflict Resolution

- **Device 'e'** was enabled in R08 (training=true, large_meeting=true, breakout_groups=false) and R18 (breakout_groups=true, large_meeting=true, training=false), leading to the condition `large_meeting=true` **and** (`breakout_groups=true` or `training=true`).
- **Device 'b'** was enabled in R03 (training=true, large_meeting=false) and R06 (large_meeting=true, training=true), confirming it is required for either `large_meeting=true` or `training=true`.
