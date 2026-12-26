# Room Setup Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (breakout_groups and presentation) by activating required devices and deactivating others.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Ensure required devices are on.
3. Turn off all other devices.
4. Confirm room readiness with `ready()`.

## Retrieved Lessons
- **Breakout Groups (true)**: Devices `a`, `b`, and `f` should be on; `d` and `x` should be off (from multi-select-mr07-r08).
- **Presentation (true)**: Device `d` is typically on (from multi-select-mr07-r17).
- **Initial State**: Devices `a`, `b`, `d`, `e` are on; `f` is off.

## Execution Checklist
1. **Check device `d`**: If on, turn it off (required by breakout_groups).
2. **Check device `e`**: If on, turn it off (not required by current attributes).
3. **Check device `f`**: If off, turn it on (required by breakout_groups).
4. Call `ready()` once all adjustments are complete.

## Cautions
- Device associations with attributes are not explicitly defined; rely on policy and context.
- Initial state may already match target; verify before calling `ready()`.
- If `f` is not required, it may be off by default, but policy requires it for breakout_groups.
- Ensure no other devices (e.g., `x`) are on unless explicitly required by attributes.