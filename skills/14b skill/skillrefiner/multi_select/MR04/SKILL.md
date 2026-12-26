---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

## Device Requirements

### Always Required
- **a (Main lighting)**: Enabled for all sessions (MR04/R01, R02, R05, R07, R13, R18, R19, R20).
- **b (Door occupancy sign)**: Enabled for all sessions (MR04/R01, R02, R05, R07, R13, R18, R19, R20).

### Required by Attribute
- **d (Video conferencing terminal)**: Required when `remote_attendees = true` (MR04/R03, R06, R07, R09, R17, R19, R20).
- **c (Projector)**: Required when `presentation = true` (MR04/R02, R06, R07, R15, R20).
- **f (Shared whiteboard link)**: Required when `breakout_groups = true` (MR04/R01, R14, R18).

### Excluded by Evidence
- **e (Lectern amplification)**: No consistent requirement across episodes. Enabled in R07, R15, R16, but not required in R01, R02, R14, R18.
- **x (Background music)**: Never rewarded (MR04/R07, R09, R10, R12, R13, R17).
- **y (Decorative lights)**: Never rewarded (MR04/R07, R09, R10, R12, R13, R17).

### Conflicts and Unresolved Cases
- **e (Lectern amplification)**: Inconsistent evidence (R07, R15, R16 require it; R01, R02, R14, R18 do not). Excluded as no definitive rule.
- **b (Door occupancy sign)**: Enabled in all cases, but MR04/R10 suggests it may be required for `training = true` (unconfirmed).
- **a (Main lighting)**: Enabled in all cases, but MR04/R13 suggests it may be required beyond `large_meeting = true` (unconfirmed).

## Actions

1. Enable **a** and **b** unconditionally.
2. If `remote_attendees = true`, enable **d**.
3. If `presentation = true`, enable **c**.
4. If `breakout_groups = true`, enable **f**.
5. Do not enable **e**, **x**, or **y** unless explicitly required by additional attributes (not confirmed).

## Final Check

Call `ready()` only when the on-list matches the above rules. Task failure indicates missing or extra devices (e.g., R04/R08/R17).