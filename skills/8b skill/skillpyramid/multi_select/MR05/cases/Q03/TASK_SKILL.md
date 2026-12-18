# Meeting Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and presentations, ensuring all required equipment is enabled based on attribute combinations.

## Possible Strategies
1. Enable foundational lighting and signage devices (a, b) for basic room visibility and occupancy tracking
2. Activate presentation equipment (c, e) when presentation is required
3. Enable collaboration tools (f) for breakout group work
4. Verify final configuration matches required attributes

## Retrieved Lessons
- From device-requirements-training-remote-presentation: Enable projector (c) and lectern amplification (e) for presentations
- From device-requirements-training-remote-breakout: Enable shared whiteboard link (f) for breakout groups
- From device-requirements-large-meetings: Always enable base devices (a, b) for room setup

## Execution Checklist
1. Enable **Main lighting (a)** for basic room visibility
2. Enable **Door occupancy sign (b)** to indicate room status
3. Enable **Projector (c)** for presentation visuals
4. Enable **Lectern amplification (e)** for presentation audio support
5. Enable **Shared whiteboard link (f)** for breakout group collaboration
6. Call **ready()** to confirm configuration

## Cautions
- Avoid enabling video conferencing terminal (d) since remote_attendees is false
- Do not assume additional devices like background music (x) or decorative lights (y) are required
- Verify all devices are enabled before final confirmation
- Follow the exact device enable sequence to ensure proper reward tracking

Current observations and environment feedback always override this skill.