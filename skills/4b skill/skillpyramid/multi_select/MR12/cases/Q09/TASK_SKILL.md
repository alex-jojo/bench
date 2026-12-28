# Device Allocation for Large Training Session

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Allocate devices for a large training session based on booking attributes, ensuring the room is ready with the correct set of enabled devices.

## Possible Strategies
1. **Identify devices required for training**: Projector (c), Lectern amplification (e).
2. **Identify devices required for large meeting**: Main lighting (a).
3. **Combine requirements**: Ensure all required devices are enabled and no unnecessary ones are included.

## Retrieved Lessons
- **Always required devices**: Main lighting (a) for any meeting.
- **Training-specific devices**: Projector (c) and Lectern amplification (e) for training sessions.
- **Avoid unnecessary devices**: Door occupancy sign (b), Video conferencing terminal (d), Shared whiteboard link (f) are not required in this scenario.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for large meetings.
2. **Enable Projector (c)**: Required for training sessions.
3. **Enable Lectern amplification (e)**: Required for training sessions.
4. **Confirm room readiness**: Call `ready()` after enabling all required devices.

## Cautions
- **Do not assume device requirements based on names**: Verify against attributes and policy.
- **Avoid enabling devices not tied to attributes**: Ensure only devices explicitly required by the booking attributes are enabled.
- **Check for fixed setup policy**: If the venue has a fixed setup policy, ensure it does not conflict with attribute-based requirements.

Current observations and environment feedback always override this skill.