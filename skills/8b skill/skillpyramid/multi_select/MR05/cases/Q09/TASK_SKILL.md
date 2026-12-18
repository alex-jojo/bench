# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with a large meeting profile, ensuring compliance with policy constraints and attribute-based requirements.

## Possible Strategies
1. Enable foundational devices (main lighting and door occupancy sign) for all training sessions
2. Add lectern amplification for audio clarity in large training groups
3. Verify no additional devices are required based on attribute combinations

## Retrieved Lessons
- **device-requirements-training-large-group**: Training sessions require main lighting (a), door occupancy sign (b), and lectern amplification (e) for large groups
- **base-devices-setup**: Always enables a and b for training sessions
- **large-group-with-presentation**: Projector (c) is only required when presentation is true, which is not the case here

## Execution Checklist
1. Enable **Main lighting (a)** for basic room illumination
2. Enable **Door occupancy sign (b)** to indicate room availability
3. Enable **Lectern amplification (e)** for audio support in large training sessions
4. Call **ready()** to confirm room setup completion

## Cautions
- Do not enable video conferencing terminal (d) or shared whiteboard link (f) when remote attendees or breakout groups are false
- Verify no additional devices are required based on the policy's "at most two attributes" rule
- The policy may require different configurations if breakout_groups or presentation attributes change

Current observations and environment feedback always override this skill.