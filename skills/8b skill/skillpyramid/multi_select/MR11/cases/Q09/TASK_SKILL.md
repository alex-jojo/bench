# Device Configuration for Training with Large Groups

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions with large groups, ensuring all required equipment is enabled while avoiding unnecessary devices.

## Possible Strategies
1. Enable main lighting (a) for large meetings
2. Activate door occupancy sign (b) for in-person attendance
3. Enable lectern amplification (e) for training sessions
4. Confirm room readiness with `ready()`

## Retrieved Lessons
- **Training sessions require amplification**: When `training = true`, enable lectern amplification (e) even if `presentation = false` (from multi-select-mr11-r12)
- **Large meetings need visibility**: Main lighting (a) and door occupancy sign (b) are required for large in-person groups (from multi-select-mr11-r01)
- **Avoid unnecessary devices**: Background music (x) and decorative lights (y) are not required for training sessions (from multi-select-mr11-r01)

## Execution Checklist
1. **Enable main lighting (a)** - Required for large meetings
2. **Enable door occupancy sign (b)** - Required for in-person large groups
3. **Enable lectern amplification (e)** - Required for training sessions
4. **Call ready()** - Confirm room configuration

## Cautions
- Do not enable video conferencing terminal (d) - No remote attendees
- Do not enable shared whiteboard link (f) - No breakout groups
- Verify no extraneous devices are activated
- This configuration assumes standard venue policies; override if specific requirements differ

Current observations and environment feedback always override this skill.