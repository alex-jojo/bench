# Setup Training Room with Breakout

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select devices for a training session with breakout groups, large meeting, and presentation needs based on booking attributes and venue policies.

## Possible Strategies
1. Identify devices required by attributes (training, presentation, breakout groups, large meeting).
2. Enable devices according to attribute-based rules and venue-fixed policies.
3. Confirm room readiness after enabling all required devices.

## Retrieved Lessons
- **device-selection-logic**: Apply attribute-based rules for training, presentation, breakout groups, and large meetings.
- **device-selection-pattern**: Prioritize attribute rules over fixed policies when resolving conflicts.
- **multi-select-mr01-r09**: Breakout groups require shared whiteboard link (f), large meetings require main lighting (a) and door sign (b), and presentations require projector (c) and lectern amplification (e).

## Execution Checklist
1. **Enable Main Lighting (a)**: Required for large meetings.
2. **Enable Door Occupancy Sign (b)**: Universally required per venue policy.
3. **Enable Projector (c)**: Required for presentation and training.
4. **Enable Lectern Amplification (e)**: Required for presentation.
5. **Enable Shared Whiteboard Link (f)**: Required for breakout groups.
6. **Call ready()**: Confirm room is ready with exactly the required devices.

## Cautions
- Do not include devices not explicitly required by attributes (e.g., background music for small groups).
- Verify that all required devices are enabled and no extras are included.
- Ensure venue-fixed policies (e.g., door sign) are respected but not assumed without evidence.
- Avoid enabling devices like video conferencing terminal (d) if remote_attendees is false.