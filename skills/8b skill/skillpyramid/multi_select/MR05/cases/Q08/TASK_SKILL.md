# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for a large meeting by adjusting switches based on the `large_meeting` attribute and confirming readiness.

## Possible Strategies
1. Identify devices that must be on/off based on `large_meeting = true` and `breakout_groups = false`.
2. Adjust switches for devices `f` and `y` to ensure they are off.
3. Confirm all required devices are on and others are off before calling `ready()`.

## Retrieved Lessons
- **Device f and y must be off**: From `multi-select-mr05-r11` and `multi-select-mr05-r03`, devices `f` and `y` are explicitly required to be off for large meetings.
- **No breakout group rules**: Since `breakout_groups = false`, the standard breakout group configuration (activating `a`, `b`, and deactivating `d`, `x`) is not required.
- **Preserve correct initial states**: Devices already in the correct state (e.g., `c`, `e`) should remain unchanged.

## Execution Checklist
1. **Check device `f`**: If on, turn it off using `set_device("f", false)`.
2. **Check device `y`**: If on, turn it off using `set_device("y", false)`.
3. **Verify final state**: Ensure `c` and `e` are on (already correct), and `f` and `y` are off.
4. **Call `ready()`**: Confirm all required devices are on and others are off, then call `ready()` with remaining calls.

## Cautions
- **No dependency on breakout groups**: Since `breakout_groups = false`, avoid applying breakout group rules.
- **No override for correct states**: Devices already in the correct state (e.g., `c`, `e`) should not be altered.
- **Limited device scope**: Focus only on `f` and `y` for this configuration; other devices are either already correct or not required.

Current observations and environment feedback always override this skill.