---
name: mr12-policy
description: Complete meeting-room setup tasks using the instance policy.
---
# Meeting-room setup

## Applicability rules

Use the instance's recorded evidence.

### Core Device Mappings
- **Training sessions** (training = true) require video conferencing terminal (d) and shared whiteboard link (f) always.
- **Remote attendance** (remote_attendees = true) requires video conferencing terminal (d).
- **Breakout groups** (breakout_groups = true) necessitate shared whiteboard link (f).
- **Large meetings** (large_meeting = true) require door occupancy sign (b) and main lighting (a).
- **Presentations** (presentation = true) require projector (c) and lectern amplification (e).

### Priority Order
Always enable main lighting (a) first, followed by door occupancy sign (b), then video conferencing terminal (d), shared whiteboard link (f), projector (c), and lectern amplification (e). Device x (Background music) is never required unless explicitly mentioned in the request.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Attribute Check**: Verify presentation, remote_attendees, training, large_meeting, and breakout_groups status.
2. **Sequential Enablement**: Activate devices in this order: main lighting (a) → door occupancy sign (b) → video conferencing terminal (d) → shared whiteboard link (f) → projector (c) → lectern amplification (e). Use reward feedback (reward:1) after each enable_device call to confirm correctness.
3. **Final Validation**: Call `ready()` only when the on-list matches the required device set based on attribute combinations. Ensure no devices are missing for confirmed requirements (e.g., 'e' for presentations or breakout groups).
