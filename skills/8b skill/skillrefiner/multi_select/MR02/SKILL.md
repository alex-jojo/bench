---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

# Device Requirements

## Main lighting (a)
- **Required always**. Enabled for all meetings (MR02/R02, MR02/R03, MR02/R05, MR02/R06, MR02/R12, MR02/R14, MR02/R17, MR02/R20).

## Door occupancy sign (b)
- **Required always**. Enabled for all meetings (MR02/R02, MR02/R03, MR02/R05, MR02/R06, MR02/R12, MR02/R14, MR02/R17, MR02/R20).

## Projector (c)
- **Required if** `presentation` is true (MR02/R04, MR02/R05, MR02/R17, MR02/R19).

## Video conferencing terminal (d)
- **Required if** `remote_attendees` is true (MR02/R02, MR02/R05, MR02/R14, MR02/R16, MR02/R17, MR02/R19).

## Shared whiteboard link (f)
- **Required if** `breakout_groups` and `training` are both true (MR02/R02, MR02/R14, MR02/R19).

## Lectern amplification (e)
- **Required if** `large_meeting` and `training` are both true (MR02/R04, MR02/R06, MR02/R14, MR02/R19).

## Background music (x) and Decorative lights (y)
- **Excluded**. Enabled in some episodes but never rewarded (MR02/R01, MR02/R09, MR02/R13, MR02/R20).

# Conflicts and Resolutions
- **MR02/R14**: `breakout_groups` and `training` true → enabled `f` (reward 1). `large_meeting` true → enabled `a`, `b`, `d`, `e` (reward 1). Confirmed as required.
- **MR02/R17**: `presentation` and `remote_attendees` true → enabled `c`, `d` (reward 1). Confirmed as required.
- **MR02/R19**: `training` and `breakout_groups` true → enabled `f`, `c`, `d` (reward 1). Confirmed as required.

# Final Setup
Enable devices based on the above conditions. Confirm readiness with `ready()` when all required devices are enabled and no extras are present.
