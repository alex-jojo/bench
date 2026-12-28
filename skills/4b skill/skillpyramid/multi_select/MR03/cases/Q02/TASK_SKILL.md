# Setup Meeting for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Set up a meeting room for a presentation in a small, in-person meeting with no remote attendees, training session, or breakout groups.

## Possible Strategies
1. Identify devices required for a presentation (projector) and general room setup (main lighting, door occupancy sign).
2. Follow the fixed policy for always-required devices (main lighting, door occupancy sign).
3. Exclude devices not needed for a small, in-person presentation (video conferencing terminal, shared whiteboard link, etc.).

## Retrieved Lessons
- **multi-select-mr03-r07**: Presentation requires projector (c) and door occupancy sign (b) when remote attendees are false.
- **multi-select-mr03-r15**: Fixed policy requires main lighting (a) and door occupancy sign (b) for general room usability.
- **multi-select-mr03-r01**: Large meetings require main lighting (a) and door occupancy sign (b), but this case is small.

## Execution Checklist
1. Enable **a (Main lighting)** for general room usability (fixed policy).
2. Enable **b (Door occupancy sign)** for room occupancy indication (fixed policy).
3. Enable **c (Projector)** for presentation visual content.
4. Call `ready()` after enabling all required devices.

## Cautions
- Avoid enabling **d (Video conferencing terminal)** or **f (Shared whiteboard link)** as they are unnecessary for a small, in-person meeting.
- Do not assume devices are required based on names alone; verify against the fixed policy and attributes.
- If `ready()` is called before all required devices are enabled, the setup fails.
- The final on-list must contain exactly the required devices (a, b, c) to confirm success.