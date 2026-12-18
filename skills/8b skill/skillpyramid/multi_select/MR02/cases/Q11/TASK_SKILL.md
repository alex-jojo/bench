# Meeting Room Setup with Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects and enables devices for a meeting room based on session attributes (breakout groups, large meeting, presentation, remote attendees, training) using a policy-driven approach.

## Possible Strategies
1. Enable main lighting (a) for large meetings, training, or remote attendees
2. Enable projector (c) for presentations and training
3. Enable video conferencing terminal (d) for remote attendees
4. Enable shared whiteboard link (f) for breakout groups
5. Enable lectern amplification (e) for large meetings
6. Confirm room readiness with final check

## Retrieved Lessons
- Main lighting (a) is required for large meetings, training, or remote attendees
- Projector (c) is needed for presentations and training
- Video conferencing terminal (d) is required for remote attendees
- Shared whiteboard link (f) is required for breakout groups
- Lectern amplification (e) is needed for large meetings
- Door occupancy sign (b) is excluded when remote attendees and training are both true
- Background music (x) and decorative lights (y) are not required for this configuration

## Execution Checklist
1. Enable device `a` (Main lighting) for large meeting, training, or remote attendees
2. Enable device `c` (Projector) for presentation and training
3. Enable device `d` (Video conferencing terminal) for remote attendees
4. Enable device `f` (Shared whiteboard link) for breakout groups
5. Enable device `e` (Lectern amplification) for large meeting
6. Call `ready()` to confirm room readiness

## Cautions
- Do not enable device `b` (Door occupancy sign) when both remote attendees and training are true
- Ensure all required devices are enabled before calling `ready()`
- Verify the final on-list contains exactly the required devices
- Do not enable unnecessary devices like `x` (Background music) or `y` (Decorative lights)
- Follow the policy of enabling devices based on attributes rather than their names
Current observations and environment feedback always override this skill.