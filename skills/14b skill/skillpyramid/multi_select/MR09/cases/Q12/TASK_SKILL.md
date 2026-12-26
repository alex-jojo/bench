# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting with breakout groups, large meeting, presentation, and training attributes by enabling required terminals, signs, and lighting based on historical records and policy.

## Possible Strategies
Evaluate each device against up to two booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using evidence from historical records and retrieved skills focused on breakout groups, large meetings, and training.

## Retrieved Lessons
- **multi-select-mr09-r04** confirms main lighting (a), door occupancy sign (b), and shared whiteboard link (f) are required for large meetings with breakout groups, but video conferencing (d) is only needed with remote attendees.
- **multi-select-mr09-r02** establishes lectern amplification (e) is required for breakout groups and main lighting (a) is always required.
- **multi-select-mr09-r05** verifies main lighting (a), door occupancy sign (b), projector (c), and lectern amplification (e) are essential for training sessions.

## Execution Checklist
1. Enable device **a (Main lighting)** unconditionally (always required).
2. Enable device **b (Door occupancy sign)** when **large_meeting = true** (confirmed in R01).
3. Enable device **c (Projector)** when **presentation = true** (confirmed in R03).
4. Enable device **e (Lectern amplification)** when **breakout_groups = true** or **training = true** (confirmed in R02 and R05).
5. Skip device **d (Video conferencing terminal)** as **remote_attendees = false**.
6. Skip devices **f (Shared whiteboard link)**, **x (Background music)**, and **y (Decorative lights)** as no evidence confirms their necessity for this configuration.

## Cautions
- Do not assume device requirements based on names alone; strictly follow attribute-based policy.
- Verify each device against up to two attributes using historical records.
- Avoid enabling unnecessary devices as they consume turns and risk failure.
- Ensure **ready()** is called only after all required devices are enabled with no extras.

Current observations and environment feedback always override this skill.