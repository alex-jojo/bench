# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with large groups by mapping attributes to required equipment.

## Possible Strategies
1. Enable main lighting (a) and door occupancy sign (b) for large meetings
2. Activate projector (c) and lectern amplification (e) for training sessions
3. Confirm setup with final ready() call

## Retrieved Lessons
- Training sessions require audio/visual support (c and e) even without presentations
- Large meetings necessitate lighting (a) and door signage (b)
- Video conferencing (d) and whiteboard links (f) are excluded when remote attendees and breakout groups are false

## Execution Checklist
- Enable device a (Main lighting) for large meetings
- Enable device b (Door occupancy sign) for large meetings
- Enable device c (Projector) for training sessions
- Enable device e (Lectern amplification) for training sessions
- Confirm room readiness with ready()

## Cautions
- Avoid enabling devices not required by attribute mappings
- Ensure all required devices are enabled before final confirmation
- Do not add extra devices that violate attribute-based selection rules

Current observations and environment feedback always override this skill.