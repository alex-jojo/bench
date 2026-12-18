# Device Setup for Training with Large Group, Presentation, and Breakout Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with large group, presentation, and breakout groups requirements.

## Possible Strategies
1. Enable base devices for training sessions (main lighting and door occupancy sign)
2. Add presentation equipment (projector and lectern amplification)
3. Include breakout group collaboration tools (shared whiteboard link)

## Retrieved Lessons
- For training sessions with large groups and presentations, always enable projector (c) and lectern amplification (e)
- Breakout groups require shared whiteboard link (f) for collaboration
- Training sessions always require main lighting (a) and door occupancy sign (b) as base devices
- Video conferencing terminal (d) is excluded when remote_attendees = false

## Execution Checklist
1. Enable **Main lighting (a)** for basic room illumination
2. Enable **Door occupancy sign (b)** to indicate room status
3. Enable **Projector (c)** for presentation visuals
4. Enable **Lectern amplification (e)** for audio support
5. Enable **Shared whiteboard link (f)** for breakout group collaboration
6. Call **ready()** to confirm room configuration

## Cautions
- Do not enable video conferencing terminal (d) when remote_attendees = false
- Verify all five attributes (training, large_meeting, presentation, breakout_groups, remote_attendees) before finalizing
- Avoid adding unnecessary devices like background music (x) or decorative lights (y)
- Ensure each device is enabled one at a time using enable_device() before calling ready()

Current observations and environment feedback always override this skill.