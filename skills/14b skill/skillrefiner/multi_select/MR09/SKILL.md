---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Always Required
- **a** (Main lighting) is always required in all scenarios.

### Conditional Requirements
- **b** (Door occupancy sign) is required if `large_meeting=true` or `training=true`.
- **c** (Projector) is required if `presentation=true`.
- **d** (Video conferencing terminal) is required if `remote_attendees=true` **or** `training=true` (e.g., MR09/R09, R19).
- **e** (Lectern amplification) is required if `training=true` **and** `presentation=true` (e.g., MR09/R09, R19).
- **f** (Shared whiteboard link) is required if `breakout_groups=true` (e.g., MR09/R14, R16).

### Excluded Devices
- **x** (Background music) and **y** (Decorative lights) are never required in any scenario.

## Conflict Resolution

- **Device d** is required in training sessions regardless of `remote_attendees` status (MR09/R09, R19), overriding earlier assumptions.
- **Device f** is required for `breakout_groups=true` (MR09/R14, R16), despite conflicting observations (MR09/R20).
- **Device e** is conditionally required only when both `training=true` and `presentation=true` (MR09/R09, R19), not for `breakout_groups=true` alone.

## Key Observations

- `a` and `b` are universally required (MR09/R01, R06, R12, R14, R16, R17).
- `d` is required for `training=true` even when `remote_attendees=false` (MR09/R09, R19).
- `f` is required for `breakout_groups=true` (MR09/R14, R16), but not confirmed for `remote_attendees=true` alone (MR09/R20).
- `e` is required only when both `training=true` and `presentation=true` (MR09/R09, R19).
- `x` and `y` are never required (MR09/R02, R04, R05, R08, R15, R20).