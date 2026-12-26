---
name: mr04-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Attribute-Driven Enablement
- **Presentation**: Enable projector (c) and lectern amplification (e)
- **Remote attendees**: Enable video conferencing terminal (d)
- **Large meeting**: Enable main lighting (a), lectern amplification (e), and door occupancy sign (b)
- **Training**: Enable shared whiteboard link (f) and projector (c)
- **Breakout groups**: Enable shared whiteboard link (f)

### Fixed Policies
- Always enable door occupancy sign (b) regardless of request
- Enable background music (x) for large meetings
- If training and remote_attendees are true, do not enable main lighting (a), door occupancy sign (b), or background music (x)
- Breakout groups require video conferencing terminal (d) even if remote_attendees is false

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Enable devices per attribute-driven rules
3. Always enable door occupancy sign (b)
4. Confirm on-list matches required devices
5. Call ready() only after confirmation
6. Avoid enabling unnecessary devices (e.g., decorative lights for small meetings)
