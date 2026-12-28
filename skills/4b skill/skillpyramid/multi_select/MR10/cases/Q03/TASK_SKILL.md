# Setup Meeting Room for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room with devices required for a presentation and breakout groups, ensuring compliance with venue policies and attribute-based setup rules.

## Possible Strategies
1. **Identify required devices** based on the attributes: `presentation` (true), `breakout_groups` (true), and fixed venue policies.
2. **Enable devices** in sequence: main lighting (a), door occupancy sign (b), projector (c), video conferencing terminal (d).
3. **Confirm readiness** by calling `ready()` after enabling all required devices.

## Retrieved Lessons
- **Main lighting (a)** is always required for any meeting (evidence from R05 and R07).
- **Door occupancy sign (b)** is required for in-person events to indicate room status (evidence from R05).
- **Projector (c)** is required for presentations (evidence from R06 and R11).
- **Video conferencing terminal (d)** is required for breakout groups, even without remote attendees (evidence from R07 and R02).

## Execution Checklist
1. **Enable main lighting (a)**: Required for all meetings.
2. **Enable door occupancy sign (b)**: Required for in-person events.
3. **Enable projector (c)**: Required for presentations.
4. **Enable video conferencing terminal (d)**: Required for breakout groups.
5. **Call `ready()`**: Confirm the room is ready with exactly the required devices.

## Cautions
- **Do not enable extra devices**: Only devices explicitly required by attributes or fixed policies should be enabled (e.g., avoid enabling shared whiteboard link `f` unless breakout groups necessitate it).
- **Verify device necessity**: Ensure no device is enabled beyond the required attributes (e.g., `large_meeting` is false, so no additional lighting is needed).
- **Venue policy compliance**: Follow the fixed setup policy, even if it differs from intuitive expectations (e.g., video conferencing terminal `d` may be required for breakout groups regardless of remote attendees).