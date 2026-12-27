---
name: mr06-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

Check the five attributes:
- If presentation is true, enable main lighting (a), projector (c), and door occupancy sign (b)
- If remote_attendees is true, enable video conferencing terminal (d)
- If large_meeting is true, ensure main lighting (a) is on
- If training is true, enable shared whiteboard link (f) or lectern amplification (e) based on needs
- Always exclude decorative lights (y) unless explicitly requested
- Do not enable door occupancy sign (b) for small meetings (large_meeting is false)
- Avoid enabling background music (x) unless explicitly required by the booking

If training is true and presentation is true, enable device f (Shared Whiteboard Link).
If breakout_groups is true, enable device d (Video Conferencing Terminal) regardless of remote_attendees.
If remote_attendees is true, enable device d (Video Conferencing Terminal).
If training is true, enable devices c (Projector), f (Shared Whiteboard Link), and e (Lectern Amplification).
If presentation is true, enable device a (Main lighting).
If breakout_groups is true, enable devices c (Projector) and f (Shared Whiteboard Link).
If large_meeting is true, enable device a (Main lighting) and x (Background music).
Skip device y (Decorative lights) in all cases.
When large_meeting is true and remote_attendees is true, enable devices a (Main lighting) and d (Video Conferencing Terminal). Do not enable device b (Door occupancy sign) or f (Shared Whiteboard Link) unless presentation or training is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five attributes from the request
2. Enable devices based on the applicability rules above
3. Confirm the on-list matches exactly the required devices
4. Use ready() only when the on-list is complete and correct
5. Verify that device f is enabled when 'training' is true
6. Ensure no unnecessary devices (e.g., b, y, x) are enabled unless explicitly required

1. Check if large_meeting is true; if so, enable device a (Main lighting) and x (Background music).
2. Check if breakout_groups is true; if so, enable device d (Video Conferencing Terminal) and devices c (Projector), f (Shared Whiteboard Link).
3. Check if remote_attendees is true; if so, enable device d (Video Conferencing Terminal).
4. Check if training is true; if so, enable devices c (Projector), f (Shared Whiteboard Link), and e (Lectern Amplification).
5. Check if presentation is true; if so, enable device a (Main lighting).
6. Skip device y (Decorative lights) in all cases.
7. Confirm readiness with ready() after enabling required devices.
