# Device Setup for Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure essential devices for meetings with remote attendees based on attribute-based policy, ensuring visibility and connectivity.

## Possible Strategies
1. Enable main lighting for visibility (required for remote attendees)
2. Activate video conferencing terminal for remote access
3. Use door occupancy sign to indicate room status

## Retrieved Lessons
- Main lighting is always required for remote attendees (from main-lighting-required)
- Video conferencing terminal is essential for remote connectivity (from multi-select-mr02-r01)
- Door occupancy sign is needed to manage room access for remote participants

## Execution Checklist
1. Enable device `a` (Main lighting) - Required for visibility with remote attendees
2. Enable device `d` (Video conferencing terminal) - Required for remote connectivity
3. Enable device `b` (Door occupancy sign) - Indicates room status for remote participants
4. Call `ready()` to confirm setup completion

## Cautions
- Do not assume additional devices are needed beyond explicitly required by attributes
- Verify all required devices are enabled before calling ready()
- Avoid enabling devices not specified in the policy for remote meetings

Current observations and environment feedback always override this skill.