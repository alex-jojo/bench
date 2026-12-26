---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy Rules
1. **Training**: If training is true, set devices 'a' and 'b' to on; if false, set them to off.
2. **Breakout Groups**: If breakout_groups is true, set 'a' and 'b' to on, 'd' and 'x' to off; if false, follow other rules.
3. **Large Meeting**: If large_meeting is true, set device 'e' to on; if false, set it to off.
4. **Remote Attendees**: If remote_attendees is true, set 'a' and 'b' to on; if false, set them to off.
5. **Presentation**: If presentation is true, set device 'c' to on; if false, set it to off.

### Execution Steps
- Check each device against the policy using current booking attributes.
- Turn devices on only when required by the policy.
- Turn devices off when not required by any attributes.
- Call ready only when all required devices are on and others are off.

### Guardrails
- Devices must be on only if required by at most two attributes.
- Devices not required by any attributes must be off.
- Validate final on-list matches policy target state.
