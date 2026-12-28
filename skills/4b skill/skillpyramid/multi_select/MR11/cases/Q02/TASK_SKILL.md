# Setup Presentation Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a reusable setup for presentation-based meetings, ensuring essential devices are enabled based on the active attributes.

## Possible Strategies
Identify devices required for presentation, enable them sequentially, and confirm readiness with `ready()`.

## Retrieved Lessons
- **multi-select-mr11-r13**: Requires projector (c) and shared whiteboard link (f) for presentation.
- **training-large-meeting-fixed-devices**: Not applicable here as training is false.

## Execution Checklist
1. **Enable Projector (c)**: Required for presentation.
2. **Enable Shared Whiteboard Link (f)**: Essential for presentation.
3. **Call `ready()`**: Confirm the room is ready with exactly the required devices.

## Cautions
- Do not enable devices not explicitly required by the attributes.
- Verify that no unnecessary devices (e.g., main lighting, door sign) are included.
- The fixed setup policy does not override attribute-based requirements unless explicitly stated.

Current observations and environment feedback always override this skill.