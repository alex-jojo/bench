---
name: mr11-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Check the five attributes:
- If training is true, enable projector (c) and shared whiteboard (f)
- If breakout_groups is true, enable shared whiteboard (f) and door sign (b)
- If large_meeting is true, enable main lighting (a) and door sign (b)
- If remote_attendees is true, enable video conferencing (d)
- If presentation is true, enable lectern amplification (e) and background music (x)
Always enable door occupancy sign (b) for any event. Do not enable decorative lights (y) when presentation, large_meeting, and breakout_groups are true and remote_attendees is false.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Start with all devices off
2. Check all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
3. Enable devices in priority order: a (large_meeting) > b (remote_attendees) > d (remote_attendees) > f (breakout_groups) > c (training/presentation) > e (presentation/training)
4. Verify no unnecessary devices are enabled
5. Confirm room readiness with ready() when on-list matches required configuration
