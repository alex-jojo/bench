# Meeting Room Device Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-based device configuration for meetings, aligning with the policy that devices depend on up to two booking attributes.

## Possible Strategies
1. **Identify active attributes**: For this booking, `presentation: true` is active.
2. **Determine device requirements**: Use rules from retrieved skills to identify which devices should be on/off.
3. **Adjust devices one at a time**: Turn on required devices and turn off non-required ones.
4. **Confirm readiness**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **attribute-based-device-configuration**: Device states depend on up to two booking attributes. For example, `presentation` may require device `a` to be on.
- **multi-select-mr07-r13**: When `presentation: true`, device `a` is required. Other devices like `d` and `y` may be turned off when `remote_attendees: false`.
- **multi-select-mr07-r09**: When `presentation: true` and `large_meeting: true`, devices `a, b, c, e` are on. However, since `large_meeting: false` here, only `presentation` influences the state.

## Execution Checklist
1. **Analyze booking attributes**: Confirm `presentation: true`, `remote_attendees: false`, `training: false`, `large_meeting: false`, `breakout_groups: false`.
2. **Determine target device states**:
   - **Device `a`**: Required for `presentation: true` (from multi-select-mr07-r13).
   - **Device `b`**: Not explicitly required for `presentation: true` alone (from multi-select-mr07-r09, which requires `large_meeting: true` for `b`).
   - **Device `d`**: May need to be turned off if not required for `presentation` (from multi-select-mr07-r09, where `d` is off when `large_meeting: true`).
   - **Device `e`**: Required for `presentation: true` (from multi-select-mr07-r13).
3. **Adjust devices**:
   - If `b` or `d` are on, turn them off.
   - Ensure `a` and `e` remain on.
4. **Call `ready()`**: Confirm all required devices are on and others are off.

## Cautions
- **Device catalog mapping**: The exact mapping between attributes and devices is inferred from examples. If the actual catalog differs, adjustments may be needed.
- **Ambiguity in rules**: Some device states (e.g., `b`, `d`) may not have clear rules for `presentation: true` alone. Use the most relevant retrieved skill (e.g., multi-select-mr07-r13) as a guide.
- **Environment feedback**: Always override this skill if the environment provides conflicting information or additional rules.

Current observations and environment feedback always override this skill.