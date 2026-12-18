# Setup Training Room Devices

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session by enabling required devices based on the provided attributes and policy.

## Possible Strategies
1. **Enable Lectern Amplification (e)**: Mandatory for all training sessions as per the `lectern-amplification-for-training` skill.
2. **Enable Main Lighting (a)**: Required as foundational lighting, dependent on the `lectern-amplification-for-training` skill.
3. **Confirm Readiness**: Use `ready()` after enabling all required devices.

## Retrieved Lessons
- **Lectern Amplification (e)** is always required when `training = true` (Constraint / Guardrails from `lectern-amplification-for-training`).
- **Main Lighting (a)** is a foundational requirement for training sessions, enabled via dependency on `lectern-amplification-for-training`.
- **Other Devices (b, c, d, f, x, y)** are excluded due to attribute values (`presentation = false`, `remote_attendees = false`, `large_meeting = false`, `breakout_groups = false`).

## Execution Checklist
1. **Enable Main Lighting (a)**: Use `enable_device("a")` to activate foundational lighting.
2. **Enable Lectern Amplification (e)**: Use `enable_device("e")` for audio support during training.
3. **Confirm Readiness**: Call `ready()` to finalize the setup.

## Cautions
- **Avoid Unnecessary Devices**: Do not enable `b`, `c`, `d`, `f`, `x`, or `y` as they are not required for this configuration.
- **Policy Compliance**: Strictly follow the policy that device requirements are based on attributes, not names.
- **Device Dependencies**: Ensure `a` (Main lighting) is enabled before `e` (Lectern amplification) as per the `lectern-amplification-for-training` workflow.

Current observations and environment feedback always override this skill.