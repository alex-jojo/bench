---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Device Requirements
- Always enable main lighting (a)
- Enable door occupancy sign (b) if large_meeting is true
- Enable video conferencing terminal (d) if remote_attendees is true
- Enable shared whiteboard link (f) if training is true or presentation is true
- Enable projector (c) if training is true or (presentation is true and remote_attendees is true)
- Enable lectern amplification (e) if training is true and presentation is true
- If breakout_groups is true, ensure shared whiteboard link (f) is on

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all attribute values (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Enable devices according to the above rules
3. Verify the device catalog (ID to name) for correct IDs
4. Confirm readiness with ready() when the on-list matches the required devices
