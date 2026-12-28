---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Device Conditions
- **a (Main lighting)**: Always required for any event.
- **b (Door occupancy sign)**: Required when training is true or large_meeting is true.
- **c (Projector)**: Required when presentation is true and training is true.
- **d (Video conferencing terminal)**: Required when remote_attendees is true.
- **e (Lectern amplification)**: Required when training is true and large_meeting is true.
- **f (Shared whiteboard link)**: Required when breakout_groups is true.
- **x (Background music)**: Never required.
- **y (Decorative lights)**: Never required.

## Actions
enable_device(a)
enable_device(b) when training or large_meeting is true
enable_device(c) when presentation and training are true
enable_device(d) when remote_attendees is true
enable_device(e) when training and large_meeting are true
enable_device(f) when breakout_groups is true
ready() after all required devices are enabled
