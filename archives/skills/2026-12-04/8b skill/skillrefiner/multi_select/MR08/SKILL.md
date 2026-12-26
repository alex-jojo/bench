name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Device Rules
- If training is true: turn on a, b, d, e, f; turn off y only if remote_attendees and breakout_groups are false.
- If breakout_groups is true: turn on a, b, c, d, e, f; turn off y only if remote_attendees is false.
- If presentation is true: turn on b, d, e; turn off f.
- If remote_attendees is true: turn on a, b; turn off y if breakout_groups is false.

### Guardrails
- Never turn off devices required by policy for remote_attendees or training (e.g., a, b, d, e, f).
- 'y' is only required when both remote_attendees and breakout_groups are true; do not set 'y' unless this condition is explicitly met.

### Final Check
Call ready() when all required devices are on and others are off.