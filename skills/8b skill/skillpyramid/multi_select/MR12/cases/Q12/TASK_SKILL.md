# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure essential devices for training sessions with presentations, large groups, and breakout group collaboration.

## Possible Strategies
1. Enable main lighting (a) for training sessions
2. Enable door occupancy sign (b) for large meetings
3. Enable projector (c) and lectern amplification (e) for training and presentations
4. Activate shared whiteboard link (f) for breakout groups
5. Confirm room readiness with final device configuration

## Retrieved Lessons
- **Shared whiteboard link (f)** is required when breakout_groups = true (from device-requirements-for-training-with-breakout-groups)
- **Main lighting (a)** and **door occupancy sign (b)** are required for training and large meetings
- **Projector (c)** and **lectern amplification (e)** are needed for training sessions with presentations
- **Video conferencing terminal (d)** is excluded since remote_attendees = false

## Execution Checklist
1. **Enable Main Lighting (a)** - Required for training sessions
2. **Enable Door Occupancy Sign (b)** - Required for large meetings
3. **Enable Projector (c)** - Required for training and presentations
4. **Enable Lectern Amplification (e)** - Required for training with large groups
5. **Enable Shared Whiteboard Link (f)** - Required for breakout groups
6. Call `ready()` to confirm device configuration

## Cautions
- Policy may differ from intuitive expectations
- Device requirements are attribute-specific, not name-based
- Training sessions have unique requirements beyond standard meetings
- No dependency on background music (x) or decorative lights (y)

Current observations and environment feedback always override this skill.