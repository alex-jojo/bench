# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with large meeting attributes, ensuring compliance with policy constraints and attribute-based requirements.

## Possible Strategies
1. Enable main lighting (a) for foundational illumination
2. Activate door occupancy sign (b) for large group management
3. Activate lectern amplification (e) for training audio support
4. Confirm room readiness with final check

## Retrieved Lessons
- Training sessions (training = true) require lectern amplification (e) for audio support
- Large meetings (large_meeting = true) necessitate door occupancy sign (b) for access management
- Main lighting (a) is required for both training and large meetings
- Video conferencing terminal (d) and shared whiteboard link (f) are not required here due to false remote_attendees and breakout_groups attributes

## Execution Checklist
1. Enable device 'a' (Main lighting) for foundational illumination
2. Enable device 'b' (Door occupancy sign) to manage large group access
3. Enable device 'e' (Lectern amplification) for training audio support
4. Call ready() to confirm room readiness

## Cautions
- Do not assume device requirements based solely on attribute names
- Verify each device's necessity against policy constraints
- Avoid enabling unnecessary devices like video conferencing terminal (d) or shared whiteboard link (f) when their attributes are false
- Ensure main lighting (a) is enabled before activating other devices

Current observations and environment feedback always override this skill.