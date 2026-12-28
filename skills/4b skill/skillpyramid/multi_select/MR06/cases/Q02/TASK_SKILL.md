# Setup Meeting for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a presentation with no remote attendees, training, large meeting, or breakout groups.

## Possible Strategies
1. **Identify presentation-specific devices**: Projector (c) is required for visual content.
2. **Apply fixed setup policy**: Main lighting (a) is always required.
3. **Exclude non-relevant devices**: Video conferencing (d), whiteboard (f), and other non-presentation-related devices are unnecessary.

## Retrieved Lessons
- **Presentation requires projector (c)**: Confirmed by skills like `multi-select-mr06-r01`.
- **Main lighting (a) is always required**: Per the fixed setup policy.
- **Remote attendees (false) and no breakout groups (false) eliminate video conferencing (d) and whiteboard (f)**.

## Execution Checklist
1. **Enable Main lighting (a)**: Required by policy.
2. **Enable Projector (c)**: Required for presentation.
3. **Call ready()**: Confirm the room is ready after enabling required devices.

## Cautions
- Do not assume devices are required based on names alone. Follow the fixed setup policy and attribute evaluations.
- If the final on-list includes extra devices (e.g., door sign b), it indicates a failure in device selection.
- Ensure no unnecessary devices (e.g., background music x, decorative lights y) are enabled.