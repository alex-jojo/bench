---
name: mr08-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Use these conditions:
- **Main lighting (a)**: always enable for large_meeting
- **Door occupancy sign (b)**: always enable for large_meeting
- **Shared whiteboard link (f)**: enable only if breakout_groups is true
- **Projector (c)**: enable if presentation is true or training is true
- **Video conferencing terminal (d)**: enable if remote_attendees is true or breakout_groups is true
- **Background music (x)**: enable if large_meeting is true or breakout_groups is true
- **Lectern amplification (e)**: enable only if presentation is true
- **Door occupancy sign (b), Background music (x), Decorative lights (y)**: never enable unless explicitly required by the request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Start with all devices off
2. Check request attributes and apply priority order: training > remote_attendees > large_meeting
3. Enable devices based on:
   - projector (c) for presentation/training
   - video conferencing terminal (d) for remote_attendees (if breakout_groups is false)
   - main lighting (a) and door occupancy sign (b) for large_meeting
   - shared whiteboard link (f) for breakout_groups
   - lectern amplification (e) for presentation
4. Verify all required devices are enabled (check on-list after each enable)
5. Confirm room is ready with ready() when on-list matches required devices
