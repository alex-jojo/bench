---
name: mr05-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Required Devices
- **Main lighting (a)** is always required for all meetings.
- **Door occupancy sign (b)** is always required regardless of other factors.
- **Projector (c)** and **Lectern amplification (e)** are required when **presentation** is true.
- **Video conferencing terminal (d)** is required when **remote_attendees** is true.
- **Shared whiteboard link (f)** is required when **training** is true or **breakout_groups** is true.

**Policy:** Do not enable devices unless their attribute condition is explicitly true. For training with breakout_groups and presentation: enable c, e, f and exclude a, b, x, y.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Start with all devices off.
2. Check attributes in order: **large_meeting → presentation → training → remote_attendees → breakout_groups**.
3. Enable devices one at a time based on the Required Devices list above.
4. Validate after each enable call; avoid repeating devices.
5. Call ready() only when the on-list matches the required devices exactly.
6. Stay within 12 total calls.
7. Policy compliance: do not assume device names indicate requirements; evaluate functional relevance to the request.
