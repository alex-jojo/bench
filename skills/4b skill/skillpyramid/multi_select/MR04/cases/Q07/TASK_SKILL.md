# Device Assignment for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign devices for a training session based on booking attributes and fixed policies.

## Possible Strategies
1. Always enable the door occupancy sign (b) per fixed policy.
2. Enable lectern amplification (e) for training sessions.
3. Exclude other devices unless explicitly required by attributes.

## Retrieved Lessons
- **Fixed Setup Policy**: Always enable `b (Door occupancy sign)`.
- **Training Requirement**: Enable `e (Lectern amplification)` for training.
- **Attribute-Based Rules**: Only enable devices directly tied to attributes (e.g., `e` for training).

## Execution Checklist
1. **Enable `b`**: Door occupancy sign is always required per policy.
2. **Enable `e`**: Lectern amplification is required for training.
3. **Call `ready()`**: Confirm the on-list contains exactly `b` and `e`.

## Cautions
- Do not enable devices not directly tied to attributes (e.g., `a`, `d`, `f`).
- The fixed policy overrides attribute-based decisions when conflicting.
- Trajectory failures indicate extra devices (e.g., `b`, `e`) are not required.

Current observations and environment feedback always override this skill.