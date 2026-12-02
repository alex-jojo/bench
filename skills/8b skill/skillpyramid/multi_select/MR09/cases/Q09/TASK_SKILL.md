# Room Setup for Large Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a large training session by turning on required devices and turning off others based on the booking attributes.

## Possible Strategies
1. Identify required devices based on `large_meeting=true` and `training=true`.
2. Adjust devices one at a time using `set_device`.
3. Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Device 'a' and 'b' must be on** when `large_meeting` and `training` are true (from `room-setup-large-training-remote`).
- **Device 'd' must be on** for large training sessions (from `multi-select-mr09-r04`).
- **Devices 'e', 'f', and 'y' must be off** when `training` is true (from `multi-select-mr09-r20`).
- **Device 'c' is already on** and remains unaffected (from `multi-select-mr09-r20`).

## Execution Checklist
1. **Check current devices**: Confirm `c`, `e`, `f`, `y` are on (initial state).
2. **Turn on 'a' and 'b'** if they are off (required for large training).
3. **Turn on 'd'** if it is off (required for large training).
4. **Turn off 'e', 'f', and 'y'** if they are on (required for training).
5. **Verify final state**: Ensure `a`, `b`, `d` are on; `e`, `f`, `y` are off.
6. **Call `ready()`** when all adjustments are complete.

## Cautions
- Do not modify devices not specified in the policy (e.g., 'x') unless breakout groups are active.
- If `breakout_groups` is true, ensure device 'x' is off using a dedicated skill.
- Reserve one call to `ready()` for final confirmation.
Current observations and environment feedback always override this skill.