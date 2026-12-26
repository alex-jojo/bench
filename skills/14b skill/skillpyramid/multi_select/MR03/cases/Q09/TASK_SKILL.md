# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions in large meetings using a policy-driven rule set based on meeting attributes.

## Possible Strategies
Use attribute-based rules to determine required devices, ensuring compliance with training-specific and large-meeting requirements while avoiding assumptions based on device names alone.

## Retrieved Lessons
- **attribute-based-device-activation**: Unified policy for device activation based on meeting attributes. Main lighting (a) is enabled for large meetings, door occupancy sign (b) for large meetings, lectern amplification (e) for training, and shared whiteboard link (f) for training.
- **multi-select-mr03-r04**: Training sessions with large meetings may require shared whiteboard link (f) even without breakout groups, as seen in successful configurations.

## Execution Checklist
1. Enable **a (Main lighting)** because `large_meeting=true`.
2. Enable **b (Door occupancy sign)** because `large_meeting=true`.
3. Enable **e (Lectern amplification)** because `training=true`.
4. Enable **f (Shared whiteboard link)** because `training=true`.
5. Confirm no other devices are required (projector, video conferencing, background music, decorative lights are excluded based on current attributes).
6. Call `ready()` to confirm room readiness.

## Cautions
- Do not assume device requirements based solely on name matches; verify against policy.
- Avoid enabling devices not explicitly required by the attribute-based rules.
- The policy may require combinations of attributes not explicitly tested in historical records.

Current observations and environment feedback always override this skill.