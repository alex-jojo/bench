# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings based on attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using a fixed setup policy.

## Possible Strategies
1. Evaluate each device against the booking attributes using conditional rules
2. Enable only devices explicitly required by the policy
3. Confirm readiness only when the on-list matches the exact required devices

## Retrieved Lessons
- **meeting-device-configuration-policy**: Conditional evaluation of device requirements based on meeting attributes
- **device-configuration-logic**: Determining required devices through attribute-based evaluation
- **multi-select-mr01-r17**: Video conferencing terminal (d) required for remote_attendees, door occupancy sign (b) for large_meeting, shared whiteboard (f) for breakout_groups
- **multi-select-mr01-r18**: Main lighting (a) and door occupancy sign (b) may be always required
- **multi-select-mr01-r01**: Projector (c), video conferencing (d), and lectern amplification (e) required for combined presentation+remote+training scenarios

## Execution Checklist
1. **Assess meeting attributes** from booking data (all false in this case)
2. **Evaluate device requirements**:
   - No devices are conditionally required when all attributes are false
   - Avoid enabling devices not explicitly required by the current attribute combination
3. **Enable required devices** one at a time (none required in this case)
4. **Confirm readiness** with `ready()` when on-list matches required devices (empty list in this case)

## Cautions
- Do not assume device requirements based on device names alone
- Follow the fixed setup policy strictly and verify against reference material
- Avoid enabling devices not required by the current attribute combination
- Task failure occurs with extra or missing devices in the final on-list

Current observations and environment feedback always override this skill.