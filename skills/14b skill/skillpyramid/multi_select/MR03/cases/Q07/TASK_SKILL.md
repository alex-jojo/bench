# Training Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions using a policy-driven rule set based on meeting attributes.

## Possible Strategies
Use meeting attributes (training, breakout_groups, etc.) to determine required devices via a unified policy, avoiding assumptions based on device names alone.

## Retrieved Lessons
- **attribute-based-device-activation**: Use meeting attributes to determine device requirements. For example, lectern amplification (e) and shared whiteboard link (f) are required when training is true.
- **multi-select-mr03-r10**: Device setup considerations for training contexts. In scenarios with training=true, devices like e and f are typically enabled.

## Execution Checklist
1. **Evaluate device requirements** based on current meeting attributes:
   - Enable **e (Lectern amplification)** when `training=true` (confirmed by attribute-based rules).
   - Enable **f (Shared whiteboard link)** when `training=true` or `breakout_groups=true` (training=true applies here).
   - Exclude **a (Main lighting)**, **b (Door occupancy sign)**, **c (Projector)**, **d (Video conferencing terminal)**, **x (Background music)**, and **y (Decorative lights)** as they are not required for this configuration (attributes like `large_meeting=false`, `remote_attendees=false`, `presentation=false`, `breakout_groups=false`).

2. **Enable required devices** one at a time using `enable_device(device)` for `e` and `f`.

3. **Confirm room readiness** by calling `ready()` once all required devices are enabled.

## Cautions
- Do not assume device requirements based solely on device names (e.g., "lectern amplification" might not be needed for all training sessions).
- The policy may require unexpected device combinations (e.g., `f` for training even without breakout groups).
- Breakout groups and remote attendees may alter requirements, but they are false in this case.

Current observations and environment feedback always override this skill.