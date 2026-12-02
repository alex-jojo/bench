---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy Mapping
- **training**: require projector (device b) and presentation (device a) when true
- **large_meeting**: require additional equipment (device d/e) when true
- **breakout_groups**: require collaboration tools (device a/d) when true
- **remote_attendees**: require video conferencing (device c) when true
- **presentation**: require projector (device a) and screen (device d) when true

### Guardrails
1. Do not turn off devices required by any attribute unless explicitly prohibited
2. Devices not required by any attribute must be off in final state
3. Breakout_groups overrides all other attributes for device d
4. At most two attributes can require any device to be on

### Procedure
1. Evaluate each device against all applicable attributes
2. Turn on devices required by at least one attribute
3. Turn off devices not required by any attribute
4. Verify device states match policy requirements before final ready()
