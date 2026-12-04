---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence and explicitly validate all booking attributes against the setup policy before adjusting devices.

## Procedure

1. Cross-reference each booking attribute (presentation, remote_attendees, training, large_meeting, breakout_groups) with the setup policy's defined device requirements.
2. Apply the following rules:
   - When breakout_groups is true, set devices d, e, f to on and c, x, y to off.
   - When presentation is true, devices a and b must be on.
   - When training is true, device d must be on.
   - When large_meeting is true, device e must be on.
   - When remote_attendees is true, device c must be on.
3. Explicitly turn off any devices not mandated by the current attribute combination.
4. Validate final device states against the policy derived from the current booking's attribute combination before calling ready().

