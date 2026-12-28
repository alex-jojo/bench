# Setup Meeting Room for Breakout and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply attribute-based rules and venue-fixed policies to select devices for a meeting with remote attendees and breakout groups.

## Possible Strategies
1. **Remote attendees (true)** require **video conferencing terminal (d)** and **background music (x)**.
2. **Breakout groups (true)** require **shared whiteboard link (f)**.
3. **Door occupancy sign (b)** is universally required per venue policy.
4. **Main lighting (a)** is only required for large meetings (false here), so it is not needed.
5. **Lectern amplification (e)** is excluded due to no presentation.

## Retrieved Lessons
- **Remote attendees** necessitate **video conferencing terminal (d)** and **background music (x)**.
- **Breakout groups** demand **shared whiteboard link (f)**.
- **Door occupancy sign (b)** is always required.
- **Main lighting (a)** is not required here as the meeting is small.
- **Lectern amplification (e)** is excluded due to no presentation.

## Execution Checklist
1. **Enable video conferencing terminal (d)** for remote attendees.
2. **Enable shared whiteboard link (f)** for breakout groups.
3. **Enable door occupancy sign (b)** per venue policy.
4. **Enable background music (x)** for remote attendees.
5. Confirm the on-list contains exactly [b, d, f, x] and call `ready()`.

## Cautions
- Avoid including devices not explicitly required by attributes (e.g., main lighting).
- Ensure venue-fixed policies (e.g., door sign) are respected.
- Double-check that no unnecessary devices (e.g., lectern amplification) are enabled.
- The final on-list must match the required devices exactly to avoid failure.