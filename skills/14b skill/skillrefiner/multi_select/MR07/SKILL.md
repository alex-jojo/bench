---
name: mr07-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Required Devices
- **c (Projector):** Required when `presentation=true` (confirmed in MR07/R02, R06, R07, R08, R09, R13, R17, R18). Excluded when `presentation=false` (e.g., MR07/R14, R15).
- **d (Video conferencing terminal):** Required when `remote_attendees=true` (confirmed in MR07/R02, R08, R09, R17). Excluded when `remote_attendees=false` (e.g., MR07/R14, R15).
- **f (Shared whiteboard link):** Required when `breakout_groups=true` (confirmed in MR07/R06, R11, R17, R19). Excluded when `breakout_groups=false` (e.g., MR07/R18, R16).
- **a (Main lighting) and b (Door occupancy sign):** Required when `large_meeting=true` or `training=true` (confirmed in MR07/R02, R05, R06, R07, R08, R09, R11, R13, R17, R18). Excluded when both `large_meeting=false` and `training=false` (e.g., MR07/R15, R16).
- **e (Lectern amplification):** Required when `presentation=true` or `training=true` (confirmed in MR07/R05, R06, R07, R08, R11, R13, R17, R18). Unresolved when both are false (e.g., MR07/R14, where `training=false` and `presentation=false` but `e` was enabled and rewarded).

### Excluded Devices
- **x (Background music) and y (Decorative lights):** Excluded under all tested conditions (no reward or enablement in successful episodes, confirmed in MR07/R01, R04, R10, R12, R16, R20).

### Unresolved Cases
- **a and b:** Their necessity when `large_meeting=true` or `training=true` is supported, but in MR07/R09, they were enabled without explicit attribute ties. No direct contradiction.
- **e:** In MR07/R14, `e` was enabled without `presentation=true` or `training=true`, but the task failed. This may indicate an untested edge case or policy ambiguity.

## Conflicts and Resolutions
- **MR07/R14 (large_meeting=true, remote_attendees=true, presentation=false, training=false):** Enabled `e` (lectern amplification) without `presentation=true` or `training=true`. This contradicts the rule for `e`, but the reward suggests it was considered correct. This remains unresolved.
- **MR07/R15 (large_meeting=false, remote_attendees=false):** `a` and `e` were enabled with rewards, but `training=false`. This may imply `a` is universally required, but the policy prohibits assuming based on device names. No definitive resolution.

## Actions
- Enable devices based on the above conditions.
- Confirm readiness with `ready()` when the on-list matches required devices.
