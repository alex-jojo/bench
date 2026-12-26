# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for training sessions with breakout groups, large meetings, presentations, and remote attendees.

## Possible Strategies
1. Enable main lighting (a) as a baseline requirement.
2. Enable door occupancy sign (b) for large meetings.
3. Enable video conferencing terminal (d) for remote attendees.
4. Enable projector (c) for presentations.
5. Enable lectern amplification (e) for training sessions.
6. Enable shared whiteboard link (f) for breakout groups.

## Retrieved Lessons
- From multi-select-mr08-r12: Training sessions with remote attendees require video conferencing (d), projector (c), main lighting (a), lectern amplification (e), and door occupancy sign (b).
- From multi-select-mr08-r06: Breakout groups require shared whiteboard link (f), and large meetings require door occupancy sign (b).
- From multi-select-mr08-r18: Presentations require projector (c), and large meetings require door occupancy sign (b).

## Execution Checklist
1. Enable device `a` (Main lighting) - Always required.
2. Enable device `b` (Door occupancy sign) - Required for large meetings.
3. Enable device `c` (Projector) - Required for presentations.
4. Enable device `d` (Video conferencing terminal) - Required for remote attendees.
5. Enable device `e` (Lectern amplification) - Required for training sessions.
6. Enable device `f` (Shared whiteboard link) - Required for breakout groups.
7. Confirm readiness with `ready()` after all required devices are enabled.

## Cautions
- Do not assume device requirements based solely on name matches; follow the fixed setup policy strictly.
- Verify all device selections against the catalog and reference material.
- Ensure exactly one `ready()` call is reserved for final confirmation.
- Avoid enabling devices not explicitly required by the attributes (e.g., background music or decorative lights).

Current observations and environment feedback always override this skill.