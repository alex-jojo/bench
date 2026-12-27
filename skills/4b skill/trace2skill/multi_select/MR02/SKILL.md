---
name: mr02-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Use the following rules to determine required devices:
- **Projector (c)**: Required if presentation is true or training is true.
- **Lectern amplification (e)**: Required if presentation is true or training is true.
- **Video conferencing terminal (d)**: Required if remote_attendees is true.
- **Main lighting (a)**: Required if large_meeting is true.
- **Door occupancy sign (b)**: Required if large_meeting is true or training is true.
- **Shared whiteboard link (f)**: Required if breakout_groups is true or training is true.
- **Background music (x)** and **Decorative lights (y)**: Never required.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups).
2. Enable devices based on the applicability rules above.
3. Disable any device not explicitly listed as required.
4. Confirm the room is ready with `ready()` only after the on-list contains exactly the required devices.
5. If breakout_groups is true, ensure device f (Shared whiteboard link) is enabled before final confirmation.
