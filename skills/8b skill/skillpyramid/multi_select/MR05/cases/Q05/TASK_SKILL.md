# Meeting Room Remote Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees, following policy and attribute-based requirements.

## Possible Strategies
1. Enable base devices (main lighting and door occupancy sign) for all meetings
2. Add video conferencing terminal for remote attendees
3. Confirm room readiness with final check

## Retrieved Lessons
- Base devices (a, b) are always required for meetings
- Video conferencing terminal (d) is required when remote_attendees is true
- Projector (c), shared whiteboard (f), and other devices are optional unless specific attributes (presentation, breakout_groups, training) are true

## Execution Checklist
1. Enable **Main lighting (a)** - Always required for basic room visibility
2. Enable **Door occupancy sign (b)** - Required to indicate room status
3. Enable **Video conferencing terminal (d)** - Required for remote attendees
4. Call ready() to confirm configuration

## Cautions
- Do not enable optional devices (c, f, x, y) unless their specific attributes are true
- Verify all attributes before final confirmation
- Respect the 12-call limit for enable_device and ready()

Current observations and environment feedback always override this skill.