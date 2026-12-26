# Meeting Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes, ensuring proper states for large meetings while deactivating unnecessary devices.

## Possible Strategies
1. **Activate Required Devices**: Turn on devices mandated by `large_meeting: true` (e.g., `a`, `b`, `c`).
2. **Deactivate Non-Essential Devices**: Turn off devices not required by the booking attributes (e.g., `y`).
3. **Verify States**: Confirm devices match the final on-list after applying all rules.

## Retrieved Lessons
- **Large Meeting Requirements**: For `large_meeting: true`, devices `a`, `b`, and `c` must be on (from `multi-select-mr06-r09`). Devices `e` and `f` are already on and remain unchanged.
- **Device `y`**: Not required for `large_meeting: true`, so it should be turned off (from `multi-select-mr06-r03`).
- **General Off States**: Devices `d` and `x` are off by default unless explicitly required (from `device-setup-for-training-and-breakout-groups`).

## Execution Checklist
1. **Check Initial State**: Devices `c`, `e`, `f`, and `y` are on. `a` and `b` are off.
2. **Activate Required Devices**:
   - Use `set_device("a", true)` to turn `a` on.
   - Use `set_device("b", true)` to turn `b` on.
3. **Deactivate Non-Essential Devices**:
   - Use `set_device("y", false)` to turn `y` off.
4. **Verify Final State**:
   - Confirm `a`, `b`, `c`, `e`, and `f` are on.
   - Ensure `d`, `x`, and `y` are off.
5. **Call `ready()`**: Once all required devices are on and others are off, call `ready()`.

## Cautions
- **Conflicting Rules**: Prioritize `large_meeting` requirements over other attributes if conflicts arise.
- **Initial State**: If devices already match the target state, no action is needed for them.
- **Remote Attendees**: Not applicable here (`remote_attendees: false`), so no action required for `d` or `x`.

Current observations and environment feedback always override this skill.