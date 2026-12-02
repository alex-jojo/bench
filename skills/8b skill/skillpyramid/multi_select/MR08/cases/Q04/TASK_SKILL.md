# Meeting Room Configuration Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room based on booking attributes and device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. **Identify Required Devices**: Based on `presentation: true` and `remote_attendees: true`, ensure devices `a`, `b`, `c`, and `d` are on.
2. **Check Initial State**: Verify current device states against the target configuration.
3. **Adjust Devices**: Turn on missing devices and turn off unnecessary ones.
4. **Confirm Readiness**: Call `ready()` when all requirements are met.

## Retrieved Lessons
- **Rule from multi-select-mr08-r16**: When `presentation` and `remote_attendees` are true, devices `a`, `b`, `c`, and `d` must be on. Devices `f` and `x` must be off.
- **Rule from multi-select-mr08-r20**: `remote_attendees: true` requires `x` and `y` to be off.
- **Rule from multi-select-mr08-r13**: `breakout_groups: true` may influence device `y` (turn it off if initially on).

## Execution Checklist
1. **Check Initial State**: 
   - Current devices on: `a`, `b`, `d`, `e`.
   - Missing required device: `c`.
   - Unnecessary devices: `e` (not specified in rules), `f`, `x` (already off).
2. **Adjust Devices**:
   - Turn on `c` (required for `presentation` and `remote_attendees`).
   - Ensure `f` and `x` are off (already off in initial state).
   - Verify `y` is off (not mentioned in initial state, but required by breakout groups).
3. **Confirm Readiness**:
   - Call `ready()` after all required devices are on and others are off.

## Cautions
- **Ambiguity with Device `e`**: The rule does not specify `e`'s state, so it may remain on unless another rule applies.
- **Breakout Groups**: Ensure `y` is off if it was initially on, even if not explicitly mentioned in the initial state.
- **Policy Compliance**: Follow the fixed setup policy strictly, as deviations may lead to task failure.

Current observations and environment feedback always override this skill.