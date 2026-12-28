# Device Allocation Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate room devices based on booking attributes (presentation, training, breakout groups, large meeting) and venue policy.

## Possible Strategies
1. **Training and Presentation**: Enable projector (c) and lectern amplification (e) for training sessions with presentations.
2. **Breakout Groups**: Enable shared whiteboard link (f) for collaborative work in smaller groups.
3. **Large Meeting**: Enable main lighting (a) as a fixed requirement for large events.
4. **Door Occupancy Sign**: Enable door occupancy sign (b) for room status tracking.

## Retrieved Lessons
- **Training and presentation** require projector (c) and amplification (e).
- **Breakout groups** require shared whiteboard link (f).
- **Large meeting** requires main lighting (a) always-on.
- **Door occupancy sign** is used for room status, enabled by default.

## Execution Checklist
1. **Enable main lighting (a)** for large meetings.
2. **Enable door occupancy sign (b)** for room status tracking.
3. **Enable projector (c)** for training and presentation.
4. **Enable shared whiteboard link (f)** for breakout groups.
5. Call `ready()` after enabling all required devices.

## Cautions
- Policy may differ from expectations; verify device requirements against attributes.
- Avoid enabling devices not explicitly tied to attributes (e.g., video conferencing for in-person events).
- Always confirm the final on-list matches the required devices before calling `ready()`.