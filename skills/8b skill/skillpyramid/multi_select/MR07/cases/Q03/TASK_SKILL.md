# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on presentation and breakout groups attributes, then confirm room readiness

## Possible Strategies
1. Analyze the current profile attributes (presentation, breakout_groups)
2. Enable devices required by the attributes using the fixed setup policy
3. Confirm room readiness with a final ready() call

## Retrieved Lessons
- Breakout groups require shared whiteboard link (f)
- Presentations require projector (c) and lectern amplification (e)
- Door occupancy sign (b) is required for occupied rooms
- Main lighting (a) is always required
- Training sessions require additional devices, but this is not a training session

## Execution Checklist
- Check if presentation is true → enable projector (c)
- Check if breakout_groups is true → enable shared whiteboard link (f)
- Enable door occupancy sign (b) to indicate room is occupied
- Enable main lighting (a) for basic room function
- Confirm room readiness with ready()

## Cautions
- Do not enable devices not explicitly required by attributes
- Verify against the fixed setup policy
- The room is considered occupied when breakout groups are present
- Always confirm with ready() after enabling all required devices

Current observations and environment feedback always override this skill.