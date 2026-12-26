# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a meeting room based on session attributes including breakout groups, large meetings, presentations, and training.

## Possible Strategies
Evaluate session attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) against device requirements using evidence from historical records and retrieved skills. Enable required devices one at a time, then confirm readiness.

## Retrieved Lessons
- **multi-select-mr10-r03**: Training sessions with breakout groups and presentations require Main lighting (a), Shared whiteboard link (f), and potentially Lectern amplification (e) (evidence from task failure when e was missing).
- **multi-select-mr10-r07**: Training with breakout groups requires Main lighting (a) and Door occupancy sign (b).
- **multi-select-mr10-r08**: Large meetings with training require Main lighting (a) and Door occupancy sign (b). Projector (c) is conditionally required for presentations, but evidence suggests it may not be needed here.

## Execution Checklist
1. **Enable Main lighting (a)**: Required for training sessions and large meetings.
2. **Enable Door occupancy sign (b)**: Required for large meetings.
3. **Enable Lectern amplification (e)**: Required for training sessions (evidence from task failure when e was missing).
4. **Enable Shared whiteboard link (f)**: Required for breakout groups.
5. **Do not enable Projector (c)**: Presentation is true, but historical evidence suggests it is not required here.
6. **Do not enable Video conferencing terminal (d)**: Remote attendees is false.
7. **Do not enable other devices (x, y)**: Decorative and not required for this configuration.

## Cautions
- Do not assume device requirements based solely on attribute names (e.g., projector for presentation).
- Verify all attributes (presentation, breakout_groups, etc.) are properly evaluated before confirming readiness.
- If task failure occurs, review enabled devices against historical records to identify missing or extraneous devices.

Current observations and environment feedback always override this skill.