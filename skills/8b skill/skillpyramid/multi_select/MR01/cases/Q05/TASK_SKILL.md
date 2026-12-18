# Device Setup for Remote Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees, ensuring compliance with venue policy and attribute-based requirements.

## Possible Strategies
1. Enable main lighting (a) as foundational requirement for any meeting
2. Activate video conferencing terminal (d) for remote participants
3. Include door occupancy sign (b) as policy-driven requirement for all meetings
4. Avoid non-essential devices like projector (c), lectern amplification (e), and shared whiteboard (f) when not required by attributes

## Retrieved Lessons
- Main lighting (a) is always required for meetings (from device-requirements-for-large-meetings)
- Video conferencing terminal (d) is mandatory when remote_attendees = true (confirmed in multi-select-mr01-r03)
- Door occupancy sign (b) is required for all meetings as a venue policy (from multi-select-mr01-r20)
- Projector (c), lectern amplification (e), and shared whiteboard (f) are excluded when their corresponding attributes (presentation, training, breakout_groups) are false

## Execution Checklist
1. Enable device 'a' (Main lighting) - Required for all meetings
2. Enable device 'd' (Video conferencing terminal) - Required for remote attendees
3. Enable device 'b' (Door occupancy sign) - Venue policy for all meetings
4. Call ready() to confirm configuration

## Cautions
- Do not enable devices based solely on their names; strictly follow attribute-based requirements
- Verify all attributes before enabling devices
- Avoid adding non-essential devices like projector (c) or shared whiteboard (f) when their corresponding attributes are false

Current observations and environment feedback always override this skill.