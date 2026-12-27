---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Evaluate devices based on the five attributes:
- Always enable 'a' (Main lighting)
- Enable 'b' (Door occupancy sign) if remote_attendees is true or any attendees are present
- Enable 'd' (Video conferencing terminal) if remote_attendees is true or presentation is true
- Enable 'c' (Projector) if training is true, presentation is true, or large_meeting is true
- Enable 'e' (Lectern amplification) if training is true and large_meeting is true
- Enable 'f' (Shared whiteboard link) if training is true or breakout_groups is true
- Enable 'x' (Background music) if large_meeting is true
- 'y' (Decorative lights) and 'b' (Door occupancy sign) are never required unless explicitly stated in the request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all attributes (training, large_meeting, remote_attendees, breakout_groups, presentation)
2. Enable 'a' (Main lighting) always
3. Enable 'b' (Door occupancy sign) if remote_attendees or any attendees are present
4. Enable 'd' (Video conferencing terminal) if remote_attendees or presentation is true
5. Enable 'c' (Projector) if training, presentation, or large_meeting is true
6. Enable 'e' (Lectern amplification) if training and large_meeting is true
7. Enable 'f' (Whiteboard link) if training or breakout_groups is true
8. Enable 'x' (Background music) if large_meeting is true
9. Disable all other devices (y, b) unless explicitly required
10. Call ready() only when the on-list matches exactly the required devices
