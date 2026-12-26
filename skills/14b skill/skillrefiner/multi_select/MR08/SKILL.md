---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Required Devices
- **a (Main lighting):** Required if `large_meeting=true`.
- **b (Door occupancy sign):** Required if `large_meeting=true`.
- **c (Projector):** Required if `presentation=true` **and** `large_meeting=true`.
- **d (Video conferencing terminal):** Required if `remote_attendees=true` **or** `training=true`.
- **e (Lectern amplification):** Required if `presentation=true` **or** `breakout_groups=true` **or** `training=true`.
- **f (Shared whiteboard link):** Required if `breakout_groups=true`.

### Excluded Devices
- **x (Background music):** Never required.
- **y (Decorative lights):** Never required.

## Key Observations
- **MR08/R01, R03, R18, R20:** Confirmed `d` is required for `training=true` regardless of `remote_attendees`.
- **MR08/R09, R14:** Confirmed `f` is required for `breakout_groups=true` even when `training=false`.
- **MR08/R04, R07, R16:** Confirmed `d` is **not** required when `remote_attendees=true` **and** `training=false`, contradicting earlier assumptions.
- **MR08/R03, R09, R14:** Confirmed `a` and `b` are required for `large_meeting=true`.
- **MR08/R10:** Confirmed `e` is required for `presentation=true` even when `training=false`.

## Conflicts and Resolutions
- **d (Video conferencing terminal):** Required when `remote_attendees=true` **or** `training=true`. Confirmed in R01, R03, R09, R14, R18, R20. However, R04 and R07 show `d` is not required when `remote_attendees=true` **and** `training=false`, indicating the condition is `remote_attendees=true` **or** `training=true`.
- **e (Lectern amplification):** Required when `presentation=true` **or** `breakout_groups=true` **or** `training=true`. Confirmed in R01, R09, R10, R14, R18.
- **c (Projector):** Required **only** when `presentation=true` **and** `large_meeting=true`. Confirmed in R03, R18.

## Unresolved Cases
- **a (Main lighting) and b (Door occupancy sign):** Required for `large_meeting=true`, but their necessity for small groups is untested.
- **e (Lectern amplification):** Required for `presentation=true` or `breakout_groups=true` even when `training=false`, but no explicit rule for this combination.
- **d (Video conferencing terminal):** Conflicting evidence exists when `remote_attendees=true` and `training=false` (e.g., R04, R07).