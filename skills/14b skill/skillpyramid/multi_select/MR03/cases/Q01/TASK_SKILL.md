# Meeting Room Device Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to a unified policy that maps meeting attributes to required devices.

## Possible Strategies
1. Evaluate each device against the policy rules using the current booking attributes.
2. Enable only the devices identified by the rules.
3. Confirm readiness with the exact required device list.

## Retrieved Lessons
- **attribute-based-device-activation**: Devices are conditionally enabled based on attributes like `presentation`, `remote_attendees`, and `training`. Main lighting (a) is enabled if `large_meeting=true` or as a default.
- **multi-select-mr03-r10**: Main lighting (a) is always required for general room readiness. Other devices like `d` (video conferencing) are excluded when `remote_attendees=false`.

## Execution Checklist
1. **Analyze booking attributes**: All attributes (`presentation`, `remote_attendees`, `training`, `large_meeting`, `breakout_groups`) are false in the current profile.
2. **Map attributes to devices**:
   - **Main lighting (a)**: Enabled by default (per `attribute-based-device-activation`).
   - All other devices (b, c, d, e, f, x, y) are not required since none of their conditional attributes are true.
3. **Enable required devices**:
   - Call `enable_device("a")` to activate main lighting.
4. **Confirm readiness**:
   - Call `ready()` after enabling the required device. The on-list should contain exactly `["a"]`.

## Cautions
- Do not assume devices are required based on names (e.g., `a` is not automatically required unless per policy).
- Verify final device list matches the policy, not assumptions.
- If any attributes change, re-evaluate device requirements using the policy rules.

Current observations and environment feedback always override this skill.