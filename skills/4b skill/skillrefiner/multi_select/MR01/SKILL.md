---
name: mr01-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Rules
- **a (Main lighting)**: Required when training is true or large_meeting is true.
- **b (Door occupancy sign)**: Required when large_meeting is true.
- **c (Projector)**: Required when presentation is true.
- **d (Video conferencing terminal)**: Required when remote_attendees is true.
- **e (Lectern amplification)**: Required when training and presentation are both true.
- **f (Shared whiteboard link)**: Required when breakout_groups is true and training is true.
- **x (Background music)**: Never required.
- **y (Decorative lights)**: Never required.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Applicability rules
Use the instance's recorded evidence.

## Device Enablement
- Enable device a if training or large_meeting is true.
- Enable device b if large_meeting is true.
- Enable device c if presentation is true.
- Enable device d if remote_attendees is true.
- Enable device e if training and presentation are both true.
- Enable device f if breakout_groups and training are both true.

## Exclusions
- Do not enable x or y under any condition.

## Notes
- Device b is always on per policy in some cases, but its necessity is not explicitly tied to attributes.
- Device f is only required when breakout_groups and training are both true.
