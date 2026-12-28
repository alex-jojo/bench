# Device Selection Based on Breakout and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required devices for a meeting with breakout groups and a presentation, ensuring compliance with venue policies and booking attributes.

## Possible Strategies
1. Identify devices required for presentation (true) and breakout groups (true).
2. Apply venue-specific policies to determine device enablement.
3. Enable devices based on attribute-value combinations.
4. Confirm readiness by validating the final on-list contains exactly the required devices.

## Retrieved Lessons
- **Device c (Projector):** Required for presentation (true).
- **Device f (Shared whiteboard link):** Essential for breakout groups (true).
- **Venue policy:** Devices are required based on up to two attributes, and fixed setup policies may influence decisions.

## Execution Checklist
1. **Enable projector (c):** Required for the presentation.
2. **Enable shared whiteboard link (f):** Required for breakout groups.
3. **Call ready():** Confirm the room is ready after enabling all required devices.

## Cautions
- Avoid enabling devices not explicitly required by attributes or policy.
- Ensure no extra devices are included beyond those necessary for the booking.
- The final on-list must contain exactly the required devices; missing or extra devices cause failure.
- The venue's fixed setup policy may influence decisions, but only if explicitly tied to attributes.