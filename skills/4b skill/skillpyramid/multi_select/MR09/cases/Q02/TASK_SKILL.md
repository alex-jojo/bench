# Setup Meeting Room for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a presentation-based meeting using the provided attributes. Enable necessary devices and confirm readiness.

## Possible Strategies
1. Identify devices required for a presentation based on the given attributes.
2. Enable identified devices one at a time.
3. Confirm the room is ready after all required devices are enabled.

## Retrieved Lessons
- **Main lighting (a)** is always required for any event (policy).
- **Projector (c)** is required for presentations (presentation = true).
- **Lectern amplification (e)** is required for presentations (presentation = true).
- **Door occupancy sign (b)** and **Video conferencing terminal (d)** are not required in this scenario (remote_attendees = false, breakout_groups = false).
- **Shared whiteboard link (f)**, **Background music (x)**, and **Decorative lights (y)** are not required based on the attributes.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for any event.
2. **Enable Projector (c)**: Required for a presentation.
3. **Enable Lectern amplification (e)**: Required for a presentation.
4. **Call ready()**: Confirm the room is ready after all required devices are enabled.

## Cautions
- Assume no remote attendees or breakout groups unless explicitly stated.
- Follow the fixed venue policy for device requirements.
- Do not enable devices not explicitly required by the attributes.
- Ensure the final on-list contains exactly the required devices to avoid failure.