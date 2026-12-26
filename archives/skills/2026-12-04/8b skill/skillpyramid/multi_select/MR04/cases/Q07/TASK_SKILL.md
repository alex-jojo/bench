# Room Setup for Training Sessions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a training session based on booking attributes and initial device states.

## Possible Strategies
1. **Analyze Booking Attributes**: Confirm `training: true` and other attributes are false.
2. **Identify Required Devices**: Use attribute-based rules to determine which devices should be on.
3. **Adjust Initial State**: Turn off devices that are incorrectly on (e.g., `e`, `y`) and ensure required devices (e.g., `f`) remain on.
4. **Confirm Readiness**: Call `ready()` when all adjustments are complete.

## Retrieved Lessons
- **Training-specific rules**: When `training: true`, device `f` should be on. Devices `e` and `y` should be off if initially on.
- **Attribute-based policy**: Use booking attributes to determine device states, prioritizing rules tied to `training`.

## Execution Checklist
- **Check device `e`**: If on, call `set_device("e", false)`.
- **Check device `y`**: If on, call `set_device("y", false)`.
- **Check device `c`**: If on, call `set_device("c", false)` (as it is not required for training).
- **Verify device `f`**: Ensure it remains on (already on in initial state).
- **Call `ready()`**: Once all adjustments are made and no other devices are on.

## Cautions
- **Unaddressed devices**: Devices like `a` and `d` are not explicitly required for training without `breakout_groups: true`.
- **Initial state overrides**: If the room starts with devices in the correct state, no action is needed for them.
- **Policy adherence**: Stick strictly to attribute-based rules; avoid manual adjustments unless explicitly required.

Current observations and environment feedback always override this skill.