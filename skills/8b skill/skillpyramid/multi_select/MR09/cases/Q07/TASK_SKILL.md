# Room Setup for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting rooms for training sessions by applying device policies based on booking attributes and ensure all required devices are in the correct state.

## Possible Strategies
1. Identify required devices based on the training attribute.
2. Adjust devices c, e, f, y according to policy rules.
3. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **Device 'c' must be on** when `training` is true (confirmed in multi-select-mr09-r20).
- **Devices 'b' and 'd' are always required to be on** regardless of attributes (confirmed in multi-select-mr09-r20).
- **Devices 'x' and 'y' must be off** when `training` is true (confirmed in multi-select-mr09-r20).
- **Device 'f' is always required to be on** (confirmed in multi-select-mr09-r20).
- **Device 'e' is not explicitly required** during training, so it should be turned off if not needed.

## Execution Checklist
1. **Check if 'b' and 'd' are on**:
   - If not, turn them on using `set_device('b', true)` and `set_device('d', true)`.
2. **Check if 'e' is off**:
   - If on, turn it off using `set_device('e', false)`.
3. **Check if 'y' is off**:
   - If on, turn it off using `set_device('y', false)`.
4. **Confirm 'c' and 'f' are on** (already on in initial state).
5. **Call `ready()`** when all required devices are on and others are off.

## Cautions
- **Initial device states may be incorrect**: Policy rules take precedence over current states.
- **Ensure 'b' and 'd' are always on** even if not explicitly mentioned in the initial state.
- **Avoid turning off required devices**: 'c' and 'f' are explicitly required for training.
- **Do not assume 'e' is required**: Turn it off if not needed to match the policy.
- **Verify all adjustments** before calling `ready()` to ensure compliance with the policy.

Current observations and environment feedback always override this skill.