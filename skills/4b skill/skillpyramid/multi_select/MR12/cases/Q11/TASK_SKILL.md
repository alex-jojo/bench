# Device Allocation Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level pattern for determining required devices in training and meeting bookings by applying attribute-driven rules to a fixed setup policy.

## Possible Strategies
- Evaluate each device against the booking attributes to determine if it's required.
- Prioritize devices required by up to two attributes.
- Always enable devices mandated by venue policy (e.g., main lighting, door occupancy sign).

## Retrieved Lessons
- **Training and presentation** require projector (c) and amplification (e).
- **Remote attendees** require video conferencing terminal (d).
- **Breakout groups** require shared whiteboard link (f).
- **Large meeting** requires main lighting (a).
- **Venue policy** mandates always-on devices (a, b).

## Execution Checklist
1. **Enable main lighting (a)**: Required for large meeting (true).
2. **Enable door occupancy sign (b)**: Always on per venue policy.
3. **Enable video conferencing terminal (d)**: Required for remote attendees (true).
4. **Enable projector (c)**: Required for training (true) and presentation (true).
5. **Enable shared whiteboard link (f)**: Required for breakout groups (true).
6. **Enable lectern amplification (e)**: Required for training (true).

## Cautions
- Only enable devices explicitly tied to attributes or venue policy.
- Avoid unnecessary devices like background music (x) or decorative lights (y).
- Confirm the final on-list matches exactly the required devices before calling `ready()`.