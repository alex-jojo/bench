---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

When remote_attendees is true, enable d (Video conferencing terminal). When breakout_groups is true, enable f (Shared whiteboard link). When training is true, enable f (Shared whiteboard link) and e (Lectern amplification). When presentation is true, enable c (Projector) and e (Lectern amplification) if remote_attendees is true. When large_meeting is true, enable a (Main lighting) and b (Door occupancy sign). When ambient sound is explicitly requested, enable x (Background music). Exclude a (Main lighting) and x (Background music) for training with remote_attendees.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Start with all devices off. 2. Check if remote_attendees is true → enable d. 3. Check if breakout_groups is true → enable f. 4. Check if training is true → enable f and e. 5. Check if presentation is true → enable c and e if remote_attendees is true. 6. Check if large_meeting is true → enable a and b. 7. Check if ambient sound is requested → enable x. 8. Disable a and x automatically for training with remote_attendees. 9. Confirm room is ready with ready() only when on-list matches required devices.
