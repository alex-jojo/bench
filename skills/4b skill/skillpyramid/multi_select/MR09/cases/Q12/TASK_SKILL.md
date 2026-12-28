# Setup Meeting Room for Training with Breakout Groups and Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device Setup for a training session with presentation, breakout groups, and large meeting attributes.

## Possible Strategies
Evaluate each device against the attributes (presentation, training, large_meeting, breakout_groups) to determine required devices. Enable devices based on policy constraints.

## Retrieved Lessons
- **multi-select-mr09-r01**: Large meetings require main lighting (a) and door occupancy sign (b). Video conferencing terminal (d) is included but not confirmed by policy.
- **multi-select-mr09-r05**: Training sessions require projector (c) and lectern amplification (e) for presentation. Breakout groups may require shared whiteboard link (f).
- **multi-select-mr09-r06**: Large meetings require main lighting (a) and door occupancy sign (b). Training sessions require projector (c) and lectern amplification (e).

## Execution Checklist
1. Enable `a` (Main lighting) for large meeting.
2. Enable `b` (Door occupancy sign) for large meeting.
3. Enable `c` (Projector) for training and presentation.
4. Enable `e` (Lectern amplification) for training.
5. Enable `f` (Shared whiteboard link) for breakout groups.
6. Call `ready()` to confirm room readiness.

## Cautions
- Policy prioritizes up to two attributes per device. Remote attendees are not present, so video conferencing terminal (d) may not be required.
- Enabling unnecessary devices (e.g., background music x) can cause failure. Only required devices should be enabled.
- Door occupancy sign (b) is included but not definitively required by policy; its necessity depends on venue setup.
- Breakout groups (true) may require shared whiteboard link (f), but this is not explicitly confirmed in all scenarios.