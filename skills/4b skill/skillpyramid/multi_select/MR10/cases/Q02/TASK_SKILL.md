# Setup Meeting Room for Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a presentation with in-person attendees, ensuring only necessary devices are enabled.

## Possible Strategies
1. Identify devices based on the "presentation" attribute and venue policy.
2. Enable devices sequentially using `enable_device`.
3. Confirm room readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **Main lighting (a)** is always required for any meeting.
- **Projector (c)** is required for a presentation.
- **Door occupancy sign (b)** is required for in-person events, even if not explicitly tied to attributes.
- **Lectern amplification (e)** is required for a presentation, as per some policies.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for any meeting.
2. **Enable Projector (c)**: Required for a presentation.
3. **Enable Door occupancy sign (b)**: Required for in-person events.
4. **Confirm room readiness**: Call `ready()` after enabling all required devices.

## Cautions
- Only enable devices directly tied to the attributes (presentation, in-person).
- Avoid unnecessary devices like shared whiteboard links (f) or decorative lights (y) unless explicitly required.
- The venue's fixed policy may override intuitive expectations; verify device requirements against attributes.

Current observations and environment feedback always override this skill.