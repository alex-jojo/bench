## Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

### Policy
Devices are configured based on booking attributes (breakout_groups, training, presentation, remote_attendees, large_meeting) to match the policy's required states:
- **breakout_groups**: devices a, b, c, d, e, f must be on
- **training**: devices a, c, e must be on
- **presentation**: devices b, d, f must be on
- **remote_attendees**: devices d, e, f must be on
- **large_meeting**: device x must be on

All other devices (y, z) must remain off unless explicitly required by an attribute.

### Guardrails
- Never turn off devices required by any attribute
- Only turn on devices explicitly required by an attribute
- When breakout_groups is false, device x must be off
- When no attributes are true, all devices must be off