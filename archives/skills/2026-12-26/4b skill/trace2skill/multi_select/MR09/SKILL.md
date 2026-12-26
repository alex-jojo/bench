---
name: mr09-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- **Video conferencing terminal (d)**: Required when remote_attendees is true
- **Projector (c) and Lectern amplification (e)**: Required when presentation is true
- **Shared whiteboard link (f)**: Required when training is true or breakout_groups is true
- **Background music (x)**: Required when training is true or large_meeting is true
- **Main lighting (a)**: Always enable
- **Door occupancy sign (b)**: Enable when large_meeting is true
- **Decorative lights (y)**: Only enable if explicitly requested

If training is true, prioritize projector (c) over other devices. Always enable main lighting (a) regardless of other attributes.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Enable devices according to the explicit requirements in the applicability rules
3. Validate final on-list contains exactly required devices (no extras or misses)
4. Call ready() only when the on-list matches the required devices
