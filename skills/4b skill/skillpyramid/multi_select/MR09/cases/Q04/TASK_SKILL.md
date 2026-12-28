# Setup Meeting Room with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine and enable the required devices for a meeting with breakout groups, presentation, and remote attendees.

## Possible Strategies
1. Identify devices required based on the given attributes (breakout groups, presentation, remote attendees).
2. Enable each required device sequentially.
3. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Remote attendees (true)** require the **Video conferencing terminal (d)**.
- **Presentation (true)** may require the **Projector (c)**.
- **Breakout groups (true)** may require the **Shared whiteboard link (f)**.
- **Main lighting (a)** is always required for any event.

## Execution Checklist
1. **Enable Main lighting (a)**: Always required for any event.
2. **Enable Projector (c)**: Required for presentation (true).
3. **Enable Video conferencing terminal (d)**: Required for remote attendees (true).
4. **Enable Shared whiteboard link (f)**: Required for breakout groups (true).
5. **Call ready()** after enabling all required devices.

## Cautions
- Avoid enabling unnecessary devices not explicitly tied to the meeting's needs.
- Ensure devices are only enabled if they align with up to two attributes.
- Current observations and environment feedback always override this skill.