# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for training sessions with breakout groups, large meetings, and presentations by evaluating session attributes against a fixed setup policy.

## Possible Strategies
1. **Attribute Mapping**: Use session attributes (presentation, training, large_meeting, breakout_groups) to determine required devices.
2. **Policy Compliance**: Follow the fixed setup policy that links attributes to device activation rules (e.g., training requires lectern amplification).
3. **Iterative Enablement**: Enable devices sequentially based on attribute-driven requirements, avoiding assumptions based on device names.

## Retrieved Lessons
- **multi-select-mr04-r08**: Training sessions require devices for presentations (projector) and breakout groups (shared whiteboard link).
- **multi-select-mr04-r17**: Breakout groups require shared whiteboard link; training sessions may require video conferencing terminal.
- **multi-select-mr04-r09**: Large meetings require door occupancy sign; training requires lectern amplification.
- **multi-select-mr04-r01**: Training sessions may require video conferencing terminal regardless of remote attendance.

## Execution Checklist
1. **Enable Main Lighting (a)**: Always required for room readiness.
2. **Enable Door Occupancy Sign (b)**: Required for large meetings (`large_meeting = true`).
3. **Enable Projector (c)**: Required for presentations (`presentation = true`).
4. **Enable Video Conferencing Terminal (d)**: Required for training sessions (`training = true`) based on historical evidence.
5. **Enable Lectern Amplification (e)**: Required for training sessions (`training = true`).
6. **Enable Shared Whiteboard Link (f)**: Required for breakout groups (`breakout_groups = true`).
7. **Confirm Readiness**: Use `ready()` after enabling all required devices.

## Cautions
- Do not assume device requirements based solely on device names (e.g., `presentation ≠ projector`).
- Verify each device against the setup policy using the provided attributes.
- Ensure exactly the required devices are enabled (no more, no less). Extra or missing devices cause failure.
- Historical data suggests `video conferencing terminal (d)` may be required for training even without remote attendees, but this requires further validation.

Current observations and environment feedback always override this skill.