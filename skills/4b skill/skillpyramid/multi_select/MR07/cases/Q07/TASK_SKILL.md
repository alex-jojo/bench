# Setup Training Room MR07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enable room devices for a training session based on booking attributes and venue policy, ensuring all required devices are activated.

## Possible Strategies
1. Identify devices required for training using attributes (training: true, others: false) and venue policy.
2. Enable devices based on up to two attributes (training, breakout_groups, remote_attendees, large_meeting).
3. Confirm room readiness with `ready()` after enabling all required devices.

## Retrieved Lessons
- **enable-devices-based-on-attributes**: Always enable main lighting (a) and door occupancy sign (b) per fixed setup policy.
- **multi-select-mr07-r09**: Training requires projector (c) and lectern amplification (e) for presentation/training.
- **multi-select-mr07-r06**: Avoid assuming device requirements from attribute names; verify against policy.

## Execution Checklist
1. **Check attributes**: Training is true, others are false.
2. **Enable always-required devices**:
   - `enable_device("a")` (Main lighting) – fixed setup policy.
   - `enable_device("b")` (Door occupancy sign) – fixed setup policy.
3. **Enable training-specific devices**:
   - `enable_device("c")` (Projector) – required for training.
   - `enable_device("e")` (Lectern amplification) – required for training.
4. **Verify no unnecessary devices**:
   - Skip `d` (Video conferencing terminal) – remote_attendees is false.
   - Skip `f` (Shared whiteboard link) – breakout_groups is false.
   - Skip `x` (Background music) and `y` (Decorative lights) – not required by policy.
5. **Confirm readiness**:
   - Call `ready()` after enabling all required devices.

## Cautions
- **Fixed setup devices** (e.g., b) are always enabled per policy.
- **Training-specific devices** (c, e) are required when training is true.
- **Do not enable** devices not tied to attributes (e.g., x, y) unless explicitly required by policy.
- **Verify** each device against policy and attributes, not just training status.

Current observations and environment feedback always override this skill.