# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on meeting attributes and presentation requirements, ensuring all necessary equipment is enabled before confirming readiness.

## Possible Strategies
1. Enable foundational devices for all meetings
2. Add presentation-specific equipment when required
3. Confirm room readiness with correct device configuration

## Retrieved Lessons
- **base-devices-setup**: Always enable Main lighting (a) and Door occupancy sign (b) for any meeting
- **device-requirements-training-presentation**: When training and presentation are true, enable Projector (c) and Lectern amplification (e)
- **large-group-with-presentation**: When large_meeting and presentation are true, enable Projector (c)
- **device-requirements-training-remote-presentation**: For training with remote attendees and presentation, enable Video Conferencing Terminal (d), Lectern amplification (e), and Projector (c)

## Execution Checklist
1. Enable **Main lighting (a)** to ensure visibility for all attendees
2. Enable **Door occupancy sign (b)** to indicate the room is in use
3. Verify both devices are enabled in the on-list
4. Call `ready()` to confirm room readiness

## Cautions
- Do not assume presentation requires projector unless explicitly triggered by attributes
- Always verify device requirements against current attributes
- The policy may differ from expectations; rely solely on provided reference material

Current observations and environment feedback always override this skill.