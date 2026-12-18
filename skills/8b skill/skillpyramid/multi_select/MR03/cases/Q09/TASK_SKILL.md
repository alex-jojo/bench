# Setup Meeting Room for Training with Large Group

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session with a large group using attribute-based device rules.

## Possible Strategies
1. Enable main lighting (a) and door occupancy sign (b) due to large_meeting and training attributes
2. Activate video conferencing terminal (d) as a policy exception for training sessions
3. Turn on lectern amplification (e) for training sessions
4. Confirm room readiness with the final ready() call

## Retrieved Lessons
- From device-requirements-based-on-attribute-specific-triggers: 
  - Main lighting (a) and door occupancy sign (b) are required for large_meeting or training
  - Lectern amplification (e) is needed for training sessions
  - Video conferencing terminal (d) is required for training regardless of remote attendance
- From multi-select-mr03-r04: 
  - Video conferencing terminal (d) is a policy exception for training sessions
  - Training sessions require d even when remote_attendees = false

## Execution Checklist
1. Enable device "a" (Main lighting) - Required for large_meeting and training
2. Enable device "b" (Door occupancy sign) - Required for large_meeting and training
3. Enable device "d" (Video conferencing terminal) - Required for training sessions
4. Enable device "e" (Lectern amplification) - Required for training sessions
5. Call ready() to confirm room setup

## Cautions
- Avoid enabling projector (c) or shared whiteboard link (f) as they are not required for this configuration
- Do not include background music (x) or decorative lights (y) as they are not tied to any attributes
- Verify that no extra devices are enabled beyond the required a, b, d, e

Current observations and environment feedback always override this skill.