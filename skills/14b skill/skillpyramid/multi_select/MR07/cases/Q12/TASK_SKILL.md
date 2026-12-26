# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with breakout groups, large meetings, and presentations using attribute-based device activation policies.

## Possible Strategies
1. Enable main lighting as a foundational requirement
2. Evaluate projector (c) for presentation attribute
3. Enable lectern amplification (e) for presentation/training
4. Enable shared whiteboard (f) for breakout groups
5. Enable door occupancy sign (b) for large meetings

## Retrieved Lessons
- Main lighting (a) is always required for room readiness (enable-main-lighting-on-room-ready)
- Devices must be evaluated against meeting attributes rather than assumed based on names (meeting-attribute-based-device-configuration)
- Training with breakout groups requires specific configurations (multi-select-mr07-r15)

## Execution Checklist
1. Enable device "a" (Main lighting) - foundational requirement
2. Enable device "b" (Door occupancy sign) - required for large_meeting=true
3. Enable device "c" (Projector) - required for presentation=true
4. Enable device "e" (Lectern amplification) - required for training=true
5. Enable device "f" (Shared whiteboard link) - required for breakout_groups=true
6. Confirm on-list contains exactly ["a", "b", "c", "e", "f"] before calling ready()

## Cautions
- Do not enable video conferencing terminal (d) when remote_attendees=false
- Verify each device against at most two attributes
- Avoid assuming requirements based solely on device names
- Task failure occurs with missing or extra devices in final on-list

Current observations and environment feedback always override this skill.