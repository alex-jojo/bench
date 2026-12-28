---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Main lighting)** is always required.
- **b (Door occupancy sign)** is required when large_meeting is true.
- **c (Projector)** is required when presentation is true or training is true.
- **d (Video conferencing terminal)** is required when remote_attendees is true.
- **e (Lectern amplification)** is required when presentation is true and training is true.
- **f (Shared whiteboard link)** is required when breakout_groups is true and presentation is true.
- **x (Background music)** and **y (Decorative lights)** are not required unless explicitly mandated by the request.

## Key Observations
- MR05/R04: a, b, c enabled for large_meeting (true), presentation (true), breakout_groups (true).
- MR05/R07: a, b, c, d enabled for remote_attendees (true), presentation (true).
- MR05/R17: a, b, c, d, e, f enabled for training (true), remote_attendees (true), breakout_groups (true).
- MR05/R19: a, b, e enabled for training (true), breakout_groups (true), presentation (false).

## Conflicts and Resolutions
- **b (Door sign)** is required for in-person events (remote_attendees false) even if large_meeting is false, as seen in MR05/R19.
- **c (Projector)** is required when presentation is true, but not always when training is true, as seen in MR05/R19.
- **f (Whiteboard link)** is required when breakout_groups and presentation are true, as in MR05/R03 and MR05/R17.

## Unresolved Cases
- The requirement for **b (Door sign)** in in-person events without large_meeting is unresolved.
- The requirement for **c (Projector)** when training is true but presentation is false is unresolved.