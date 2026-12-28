---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- Always enable device 'a' (Main lighting) and 'b' (Door occupancy sign) by fixed policy.
- If 'presentation' is true, enable device 'c' (Projector) and 'e' (Lectern amplification).
- If 'training' is true, enable device 'c' (Projector), 'd' (Video conferencing terminal), and 'f' (Shared whiteboard link).
- If 'breakout_groups' is true, enable device 'f' (Shared whiteboard link).

## Key observations
- MR03/R01: 'a' and 'b' are always required (fixed policy).
- MR03/R05: 'd' is enabled for 'training' (true), not 'remote_attendees' (false).
- MR03/R06: 'a' and 'b' are enabled by fixed policy, not attributes.
- MR03/R16: 'd' is enabled for 'training' (true), not 'remote_attendees' (false).
- MR03/R20: 'a' and 'b' are enabled by fixed policy for 'large_meeting' (true).

## Conflicts resolved
- 'd' is required for 'training' (true), not 'remote_attendees' (false) as in MR03/R03.
- 'f' is required for 'training' (true) or 'breakout_groups' (true), as in MR03/R04 and R18.
