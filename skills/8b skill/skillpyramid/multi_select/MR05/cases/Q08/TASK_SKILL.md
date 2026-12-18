# Meeting Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a large meeting by enabling foundational devices and any attribute-specific equipment based on the booking profile.

## Possible Strategies
1. Enable base devices for all meetings
2. Add specialized equipment based on large_meeting attribute
3. Confirm room readiness with final check

## Retrieved Lessons
- Base devices (a, b) are always required for any meeting configuration
- No additional devices are needed for large meetings without remote attendees, presentations, or breakout groups

## Execution Checklist
1. Enable **Main lighting (a)** to ensure visibility for all attendees
2. Enable **Door occupancy sign (b)** to indicate the room is in use
3. Call `ready()` to confirm the room is configured correctly

## Cautions
- Do not enable devices for attributes not explicitly true (e.g., remote_attendees is false)
- Verify the final on-list contains exactly the required devices before confirming readiness
- Avoid assuming additional requirements beyond the stated attributes

Current observations and environment feedback always override this skill.