# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large meeting with remote attendees, breakout groups, and training sessions by enabling core lighting/occupancy and attribute-specific devices.

## Possible Strategies
1. Reuse core lighting/occupancy setup for large meetings (a, b)
2. Enable video conferencing terminal (d) for remote attendees
3. Enable lectern amplification (e) for training
4. Enable shared whiteboard link (f) for breakout groups

## Retrieved Lessons
- **enable-main-lighting-and-door-occupancy-for-large-meetings**: Required for large meetings (a, b)
- **multi-select-mr05-r17**: Training sessions require lectern amplification (e) and breakout groups require shared whiteboard link (f)
- **multi-select-mr05-r06**: Remote attendees require video conferencing terminal (d)

## Execution Checklist
1. Reuse core lighting/occupancy setup (a, b) for large meetings
2. Enable device d (Video conferencing terminal) for remote attendees
3. Enable device e (Lectern amplification) for training
4. Enable device f (Shared whiteboard link) for breakout groups
5. Confirm on-list contains [a, b, d, e, f] before calling ready()

## Cautions
- Do not assume device requirements based on name similarity to attributes
- Verify each device against policy, not just attribute matching
- Avoid enabling devices not explicitly required by the booking profile
- Ensure no extra devices are included (e.g., c, x, y)

Current observations and environment feedback always override this skill.