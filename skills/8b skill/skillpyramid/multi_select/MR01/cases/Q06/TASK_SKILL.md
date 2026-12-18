# Setup Meeting Room with Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for a session with breakout groups and remote attendees.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement
2. Activate video conferencing terminal (d) for remote attendees
3. Enable shared whiteboard link (f) to support breakout groups
4. Confirm room readiness with final check

## Retrieved Lessons
- For remote attendees, video conferencing terminal (d) is essential
- Breakout groups require shared whiteboard link (f) for collaboration
- Main lighting (a) is always required for room usability

## Execution Checklist
- Check if remote_attendees is true (current profile indicates true)
- Enable device 'd' (Video conferencing terminal) for remote participation
- Enable device 'f' (Shared whiteboard link) for breakout group collaboration
- Enable device 'a' (Main lighting) as baseline requirement
- Call ready() to confirm room setup completeness

## Cautions
- Avoid enabling devices not explicitly required by attributes
- Verify device necessity against policy constraints
- Ensure all required devices are enabled before confirming readiness
- Do not assume additional requirements beyond stated attributes

Current observations and environment feedback always override this skill.