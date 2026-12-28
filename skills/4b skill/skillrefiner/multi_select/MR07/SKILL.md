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
- **a (Main lighting)**: Always required (fixed setup policy) as evidenced in MR07/R02, MR07/R07, MR07/R13, and MR07/R18.
- **b (Door occupancy sign)**: Always required (fixed setup policy) as it is enabled in all successful traces regardless of attributes.
- **c (Projector)**: Required when **presentation** is true or **remote_attendees** is true (MR07/R02, MR07/R08, MR07/R13).
- **d (Video conferencing terminal)**: Required when **remote_attendees** is true (MR07/R02, MR07/R08, MR07/R13).
- **e (Lectern amplification)**: Required when **presentation** is true (MR07/R02, MR07/R08, MR07/R13).
- **f (Shared whiteboard link)**: Required when **breakout_groups** is true (MR07/R07, MR07/R11).
- **x (Background music)**: Never required.
- **y (Decorative lights)**: Never required.

## Key Observations
- MR07/R02: 'a' and 'b' are always on, 'c' and 'e' for presentation, 'd' for remote_attendees.
- MR07/R06: 'a', 'b', 'c', 'e', 'f' enabled for large_meeting, training, breakout_groups.
- MR07/R07: 'a', 'b', 'c', 'd', 'e', 'f' enabled for presentation, remote_attendees, breakout_groups.
- MR07/R13: 'a', 'b', 'c', 'd' enabled for large_meeting, presentation, remote_attendees.
- MR07/R17: 'a', 'b' fixed, 'd' for remote_attendees, 'f' for breakout_groups.

## Conflicts Resolved
- 'a' and 'b' are fixed, not dependent on attributes (MR07/R01, MR07/R05, MR07/R16).
- 'f' is required for breakout_groups (MR07/R07, MR07/R11), not training or large_meeting.
- 'c' is required for presentation or remote_attendees (MR07/R02, MR07/R08), not training alone.
