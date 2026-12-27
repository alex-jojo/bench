---
name: mr03-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Check the five attributes:
- Always enable a (Main lighting) and b (Door occupancy sign)
- For large_meeting: enable d (Video conferencing terminal), e (Lectern amplification)
- For remote_attendees: enable d (Video conferencing terminal)
- If training is true: enable c (Projector), d (Video conferencing terminal), e (Lectern amplification); if breakout_groups is true, enable f (Shared whiteboard link)
- If presentation is true: enable c (Projector)
- Background music (x) is required only if the request specifies ambient sound needs
- Exclude b (Door occupancy sign) and y (Decorative lights) unless explicitly required by the booking attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify training, presentation, remote_attendees, large_meeting, and breakout_groups attributes
2. Enable devices based on the five attributes
3. Confirm the on-list contains exactly: a (Main lighting), d (Video conferencing terminal), e (Lectern amplification), f (Shared whiteboard link)
4. Use ready() only when the on-list is correct.
5. Check breakout_groups attribute. If true, enable device d (Video conferencing terminal) before final confirmation.
