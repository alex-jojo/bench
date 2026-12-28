---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- Enable `a` (Main lighting) when `large_meeting` is true.
- Enable `b` (Door occupancy sign) when `large_meeting` is true.
- Enable `c` (Projector) when `training` or `presentation` is true.
- Enable `d` (Video conferencing terminal) when `remote_attendees` is true.
- Enable `e` (Lectern amplification) when `presentation` is true.
- Enable `f` (Shared whiteboard link) when `breakout_groups` is true and `presentation` is false.

## Key Observations
- `f` is required for `breakout_groups` when `presentation` is false (Cluster 0).
- `a` and `b` are required for `large_meeting` (Cluster 1).
- `c` is required for `training` or `presentation` (Cluster 1).
- `d` is required for `remote_attendees` (Cluster 1).
- `e` is required for `presentation` (MR12/R06).
- `f` is not required when `presentation` is true (MR12/R07).

## Conflicts Resolved
- `f` is required only when `breakout_groups` is true and `presentation` is false (Cluster 0).
- `a` and `b` are required for `large_meeting` (Cluster 1).
- `e` is required for `presentation` (MR12/R06).
