---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Always enable main lighting (a) and door occupancy sign (b) as fixed setup.

If training is true, enable projector (c), video conferencing terminal (d), shared whiteboard link (f), and lectern amplification (e).
If breakout_groups is true, enable video conferencing terminal (d), shared whiteboard link (f), and lectern amplification (e).
If large_meeting is true, enable main lighting (a), door occupancy sign (b), lectern amplification (e), and shared whiteboard link (f).
If remote_attendees is true, enable video conferencing terminal (d).
If presentation is true, enable projector (c), lectern amplification (e), and shared whiteboard link (f). For training=true, skip door occupancy sign (b) and decorative lights (y). Background music (x) is only required if explicitly stated in the request.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all five attributes (large_meeting, breakout_groups, presentation, training, remote_attendees).
2. Enable devices based on the applicability rules above.
3. Before enabling device d, confirm remote_attendees is true.
4. Call ready() after all required devices are enabled and the on-list matches the task requirements.
