name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
This venue uses one fixed setup policy. Decide whether each device should be on when the room is ready. Each candidate may be always required, never required, or required according to at most two of the five attributes. Evaluate each candidate separately.

#### Policy Rules
- When breakout_groups is true, set devices a, b, f to on and d, x, y to off
- training → a and b; presentation → c; breakout_groups → c; large_meeting → a
- Devices are set on if required by any combination of up to two attributes (remote_attendees, large_meeting, breakout_groups, training, presentation), and off otherwise.
- If presentation and large_meeting are true, and remote_attendees is true, then set devices a, b, c, d, e to on. Else, if presentation and large_meeting are true, set a, b, c, e to on.

#### Guardrails
- Only adjust devices that are explicitly required by presentation, remote_attendees, training, large_meeting, or breakout_groups. Do not toggle devices not covered by these attributes.