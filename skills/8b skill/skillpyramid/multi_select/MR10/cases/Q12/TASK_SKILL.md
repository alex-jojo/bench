# Device Requirements for Training with Breakout Groups, Presentation, and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with breakout groups, presentations, and large meetings by combining foundational setup with presentation and collaboration tools.

## Possible Strategies
1. Enable foundational lighting and occupancy management (always required)
2. Activate presentation equipment based on presentation attribute
3. Configure breakout group support through collaborative tools
4. Ensure adequate coverage for large group dynamics
5. Verify device requirements align with training session protocols

## Retrieved Lessons
- **Foundational Setup**: Always requires main lighting (a) and door occupancy sign (b) from main-lighting-and-door-sign skill
- **Presentation Requirements**: Projector (c) and lectern amplification (e) are needed for training sessions with presentations
- **Breakout Groups**: Shared whiteboard link (f) is required for collaborative work
- **Large Meeting**: No additional devices needed beyond foundational setup and breakout group tools

## Execution Checklist
1. Enable main lighting (a) for basic room illumination
2. Enable door occupancy sign (b) to indicate room status
3. Enable projector (c) for presentation needs
4. Enable lectern amplification (e) for training audio support
5. Enable shared whiteboard link (f) for breakout group collaboration
6. Call ready() to confirm room setup

## Cautions
- Avoid enabling video conferencing terminal (d) since remote_attendees is false
- Do not include decorative lights (y) or background music (x) as they are not required
- Ensure all devices are enabled before calling ready()
- Verify that no unnecessary devices are included in the final configuration

Current observations and environment feedback always override this skill.