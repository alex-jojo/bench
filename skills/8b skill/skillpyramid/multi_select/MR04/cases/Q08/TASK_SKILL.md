# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large meeting based on the venue's fixed setup policy and meeting attributes.

## Possible Strategies
1. Enable main lighting (a) as a foundational requirement for any meeting
2. Activate door occupancy sign (b) for large meetings
3. Avoid non-essential devices like projectors (c), video conferencing (d), and whiteboards (f) when not needed

## Retrieved Lessons
- Main lighting (a) is always required for meetings
- Door occupancy sign (b) is required for large meetings
- Video conferencing (d) and projectors (c) are only needed for remote attendees or presentations
- Shared whiteboard link (f) is required for breakout groups

## Execution Checklist
1. Enable device a (Main lighting) - Required for all meetings
2. Enable device b (Door occupancy sign) - Required for large meetings
3. Confirm room readiness with ready()

## Cautions
- Do not enable devices for attributes that are explicitly false (e.g., no presentations, no remote attendees)
- Avoid adding non-essential devices like decorative lights (y) or background music (x)
- Ensure main lighting is enabled first as it's a foundational requirement

Current observations and environment feedback always override this skill.