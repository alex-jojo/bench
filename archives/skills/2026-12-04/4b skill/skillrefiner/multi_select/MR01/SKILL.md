---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Policy Mapping
- training: ['a', 'b', 'c', 'e']
- breakout_groups: ['a', 'b', 'd', 'e']
- large_meeting: ['d', 'e', 'f']
- presentation: ['a', 'c']
- remote_attendees: ['c', 'e']

### Guardrails
1. A device may only be set to 'on' if it is required by at least one of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).
2. Devices must be on if required by any two attributes; otherwise, they must be off.
3. Always consult the device catalog for attribute-device mappings before making changes.

### Procedure
1. For each device, check if it is required by any attribute(s) based on the policy mapping.
2. If required by one or two attributes, turn it on.
3. If not required by any attribute, turn it off.
4. Verify that all devices match the final state after applying the policy.
