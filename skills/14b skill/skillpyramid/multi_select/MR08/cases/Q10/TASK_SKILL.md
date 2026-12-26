# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for training sessions with remote attendees, breakout groups, and large meetings.

## Possible Strategies
1. Parse booking attributes (training, remote_attendees, breakout_groups, large_meeting)
2. Map attributes to required devices using policy rules:
   - Always enable main lighting (a) and door occupancy sign (b) for large meetings
   - Enable video conferencing terminal (d) for remote attendees
   - Enable lectern amplification (e) for training sessions
   - Enable shared whiteboard link (f) for breakout groups
3. Confirm readiness with ready() when all required devices are enabled

## Retrieved Lessons
- From multi-select-mr08-r12: Video conferencing (d) and shared whiteboard (f) are critical for remote and breakout scenarios
- From multi-select-mr08-r15: Main lighting (a) and door sign (b) are standard for large meetings
- From multi-select-mr08-r06: Shared whiteboard (f) is essential for breakout groups
- From multi-select-mr08-r14: Confirm successful configuration with a, b, d, e, f in similar scenarios

## Execution Checklist
1. Enable main lighting (a) - Always required for visibility
2. Enable door occupancy sign (b) - Required for large meetings
3. Enable video conferencing terminal (d) - Required for remote attendees
4. Enable lectern amplification (e) - Required for training sessions
5. Enable shared whiteboard link (f) - Required for breakout groups
6. Confirm readiness with ready() when all five devices are enabled

## Cautions
- Do not assume device requirements based solely on device names
- Verify each device against booking attributes before enabling
- Avoid enabling projector (c) when presentation is false
- Do not include background music (x) or decorative lights (y) unless explicitly required
- A successful final on-list must contain exactly the required devices (a, b, d, e, f) for this configuration

Current observations and environment feedback always override this skill.