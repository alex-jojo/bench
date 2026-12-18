# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes (training, remote attendees, presentation, large meeting, breakout groups) using a fixed setup policy.

## Possible Strategies
1. Enable base devices (a, b) for all meetings
2. Add presentation equipment (c, e) for presentation and large meetings
3. Include video conferencing (d) for remote attendees
4. Add breakout tools (f) for breakout groups

## Retrieved Lessons
- Base devices (a, b) are always required for training sessions
- Presentation requires projector (c) and lectern amplification (e)
- Remote attendees need video conferencing terminal (d)
- Breakout groups require shared whiteboard link (f)
- Large meetings necessitate additional visual/audio equipment

## Execution Checklist
1. Enable **Main lighting (a)** - Required for all meetings
2. Enable **Door occupancy sign (b)** - Required for all meetings
3. Enable **Projector (c)** - For presentation and large meetings
4. Enable **Lectern amplification (e)** - For training sessions
5. Enable **Video conferencing terminal (d)** - For remote attendees
6. Enable **Shared whiteboard link (f)** - For breakout groups
7. Call **ready()** to confirm setup

## Cautions
- Do not enable background music (x) or decorative lights (y) unless explicitly required
- Verify all devices are enabled before calling ready()
- Training bookings start with all devices off, so each device must be enabled explicitly
- The fixed setup policy may require devices based on combinations of attributes, not individual attributes

Current observations and environment feedback always override this skill.