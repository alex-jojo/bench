---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- Always enable "a" (Main lighting)
- Enable "c" (Projector) if presentation is true
- Enable "d" (Video conferencing terminal) if remote_attendees is true
- Enable "f" (Shared whiteboard link) if training is true
- Enable "x" (Background music) only if breakout_groups is true and large_meeting is false
- Avoid enabling "b" (Door occupancy sign) unless explicitly required

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check if training is true → enable projector (c), shared whiteboard (f), and lectern amplification (e)
2. Check if remote_attendees is true → enable video conferencing terminal (d)
3. Check if breakout_groups is true → enable video conferencing terminal (d) and background music (x)
4. Check if large_meeting is true → enable main lighting (a)
5. Verify on-list contains exactly the required devices. Reject any unnecessary enables like door sign (b) or decorative lights (y).
