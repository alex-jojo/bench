# Setup Meeting Room for Breakout Groups with Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and remote attendees using foundational setup rules and attribute-based device requirements.

## Possible Strategies
1. Enable foundational equipment first (main lighting and door occupancy sign)
2. Activate video conferencing terminal for remote attendees
3. Include shared whiteboard link for breakout group collaboration
4. Final confirmation with ready() call

## Retrieved Lessons
- Breakout groups require collaborative tools like shared whiteboard link
- Remote attendees necessitate video conferencing terminal
- Foundational equipment (lighting, occupancy sign) is always required
- Avoid enabling non-essential devices like projector or decorative lights

## Execution Checklist
- Enable device a (Main lighting)
- Enable device b (Door occupancy sign)
- Enable device d (Video conferencing terminal)
- Enable device f (Shared whiteboard link)
- Call ready() to confirm room readiness

## Cautions
- Do not enable devices unrelated to breakout groups or remote attendees
- Verify all required devices are enabled before final confirmation
- Avoid repeating device enables or using invalid IDs
- The on-list must contain exactly the required devices for success

Current observations and environment feedback always override this skill.