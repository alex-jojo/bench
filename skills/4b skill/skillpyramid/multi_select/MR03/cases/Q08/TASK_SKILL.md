# Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device setup for large meetings based on venue policy and attribute definitions.

## Possible Strategies
1. Identify devices required for large meetings by evaluating attributes and historical policies.
2. Enable necessary devices based on the fixed setup policy for large meetings.
3. Confirm room readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Large meeting (true)**: Requires **a (Main lighting)** and **b (Door occupancy sign)** as per fixed setup policy.
- **Presentation (false)**: Excludes **c (Projector)** and **e (Lectern amplification)**.
- **Remote attendees (false)**: Excludes **d (Video conferencing terminal)**.
- **Breakout groups (false)**: Excludes **f (Shared whiteboard link)**.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for any event, including large meetings.
2. **Enable Door occupancy sign (b)**: Required for large meetings to indicate room occupancy.
3. **Call ready()**: Confirm the on-list contains exactly the required devices.

## Cautions
- Assume no remote attendees or presentations unless explicitly stated.
- Avoid unnecessary devices not tied to large_meeting or related attributes.
- The fixed setup policy may require additional devices not explicitly tied to attributes, but this is unconfirmed by the evidence.