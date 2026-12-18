# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with remote attendees, breakout groups, and large meetings by applying attribute-based device rules.

## Possible Strategies
1. Enable video conferencing terminal for remote attendees
2. Activate shared whiteboard link for breakout groups
3. Enable main lighting for large meetings
4. Use lectern amplification for training sessions
5. Always enable door occupancy sign

## Retrieved Lessons
- **Video Conferencing Terminal (d):** Required for remote attendees (enabled via reuse skill)
- **Door Occupancy Sign (b):** Always required for room management
- **Shared Whiteboard Link (f):** Required for breakout groups
- **Main Lighting (a):** Required for large meetings
- **Lectern Amplification (e):** Required for training sessions

## Execution Checklist
1. Enable **Video Conferencing Terminal (d)** via reuse skill for remote attendees
2. Enable **Door Occupancy Sign (b)** as it is always required
3. Enable **Shared Whiteboard Link (f)** for breakout groups
4. Enable **Main Lighting (a)** for large meetings
5. Enable **Lectern Amplification (e)** for training sessions
6. Confirm no other devices (c, x, y) are enabled
7. Call `ready()` to finalize configuration

## Cautions
- Do not enable projector (c) as presentation is false
- Avoid enabling background music (x) or decorative lights (y) unless explicitly required
- Verify all devices match the fixed setup policy based on attributes
- Ensure no device is enabled that doesn't meet the two-attribute maximum rule

Current observations and environment feedback always override this skill.