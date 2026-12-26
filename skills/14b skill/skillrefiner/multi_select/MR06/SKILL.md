---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Required Conditions
- **c (Projector)**: Required when `presentation` is true.
- **d (Video conferencing terminal)**: Required when `remote_attendees` is true.
- **e (Lectern amplification)**: Required when `training` is true.
- **a (Main lighting)**: Required when `large_meeting` is true.
- **b (Door occupancy sign)**: Required when `large_meeting` is true **and** `remote_attendees` is false.
- **f (Shared whiteboard link)**: Required when `breakout_groups` is true **or** `training` is true.

### Excluded Devices
- **x (Background music)**: Never required.
- **y (Decorative lights)**: Never required.

### Special Cases
- When `large_meeting` is true **and** `breakout_groups` is true, **a** is required (as part of `large_meeting`).
- When `large_meeting` is true **and** `remote_attendees` is true, **b** is not required (due to conflict in R14 vs R10).

## Conflict Resolution
- **a (Main lighting)**: Required for `large_meeting` regardless of other attributes (supported by R01, R05, R06, R17; contradicted in R19 but resolved by task failure due to missing a).
- **b (Door occupancy sign)**: Required only when `large_meeting` is true **and** `remote_attendees` is false (R10 vs R14).
- **f (Shared whiteboard link)**: Required for `breakout_groups` or `training` (R05, R06, R11, R19).

## Key Observations
- **R10**: `large_meeting=true`, `remote_attendees=false` → b required (rewarded). a enabled (rewarded) due to `large_meeting=true`.
- **R14**: `large_meeting=true`, `remote_attendees=true` → b not required (no reward), a required (rewarded).
- **R19**: `large_meeting=true`, `breakout_groups=true` → f required (rewarded), a required (missing, task failed).
- **R06**: `large_meeting=true`, `breakout_groups=true` → a enabled (rewarded), f enabled (rewarded).
- **R17**: `large_meeting=true`, `remote_attendees=true` → a and b enabled (both rewarded), confirming a is required for `large_meeting`.
