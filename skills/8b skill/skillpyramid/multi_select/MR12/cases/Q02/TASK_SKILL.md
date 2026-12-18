# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices based on presentation status and attendee attributes, ensuring all required equipment is enabled before confirming readiness.

## Possible Strategies
1. Enable main lighting (a) as a mandatory device
2. Activate projector (c) for presentation requirements
3. Avoid enabling non-essential devices like video conferencing terminal (d) or shared whiteboard link (f) when not required
4. Confirm final configuration with ready() call

## Retrieved Lessons
- Main lighting (a) is always required for room setup
- Projector (c) is required when presentation is true
- Video conferencing terminal (d) only needed for remote attendees
- Shared whiteboard link (f) requires breakout groups
- Lectern amplification (e) is tied to training sessions
- Door occupancy sign (b) is needed for large meetings

## Execution Checklist
1. Enable main lighting (a) - Always required
2. Enable projector (c) - Required for presentation
3. Verify no other devices are enabled (d, e, f, b, x, y)
4. Call ready() to confirm configuration

## Cautions
- Do not enable devices based solely on their names
- Prioritize policy over intuitive expectations
- Avoid adding extra devices not explicitly required by attributes
- Ensure no devices are left out that are mandated by the setup policy

Current observations and environment feedback always override this skill.