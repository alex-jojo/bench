# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the required devices for a meeting room setup based on presentation and breakout group attributes, ensuring compliance with the venue's fixed setup policy.

## Possible Strategies
1. Enable main lighting (a) for basic visibility
2. Activate projector (c) for presentation needs
3. Enable lectern amplification (e) to support audio during presentations
4. Activate shared whiteboard link (f) to facilitate breakout group collaboration
5. Confirm room readiness by calling the ready() function

## Retrieved Lessons
- Main lighting (a) is required for visibility in all sessions with breakout groups
- Projector (c) and lectern amplification (e) are required for presentations
- Shared whiteboard link (f) is required for breakout group activities
- Door occupancy sign (b) is excluded when training is false and remote attendees are absent

## Execution Checklist
- Enable device `a` (Main lighting) for visibility
- Enable device `c` (Projector) for presentation display
- Enable device `e` (Lectern amplification) for audio support
- Enable device `f` (Shared whiteboard link) for breakout group collaboration
- Call `ready()` to confirm room readiness

## Cautions
- Avoid enabling devices not explicitly required by the attributes
- Do not assume device requirements based on names alone
- Ensure no unnecessary devices are included in the final configuration
- Verify each device's relevance to the specific combination of attributes

Current observations and environment feedback always override this skill.