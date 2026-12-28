---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- Enable device 'a' (Main lighting) when large_meeting is true or presentation is true.
- Enable device 'b' (Door occupancy sign) as per fixed policy regardless of attributes.
- Enable device 'c' (Projector) when training is true.
- Enable device 'd' (Video conferencing terminal) when remote_attendees is true.
- Enable device 'e' (Lectern amplification) when presentation is true.
- Enable device 'f' (Shared whiteboard link) when breakout_groups is true.

## Key Observations
- Trace MR04/R03: 'b' and 'e' enabled despite not being required, but 'd' and 'f' missing for remote_attendees and breakout_groups.
- Trace MR04/R17: 'c' missing for training, leading to failure.
- Trace MR04/R15: 'a', 'b', 'c', 'd', 'e', 'f' enabled for large_meeting, remote_attendees, presentation, and breakout_groups.
- Trace MR04/R18: 'a', 'b', 'f' enabled for small group, in-person, no training, no presentation, breakout_groups.

## Conflicts Resolved
- 'b' is always required per fixed policy, not dependent on attributes.
- 'c' is required for training, not dependent on remote_attendees.
- 'd' is required for remote_attendees, not breakout_groups.
- 'f' is required for breakout_groups, not training.
