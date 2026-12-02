# Configure Room Devices for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes `breakout_groups` and `presentation`, ensuring required devices are on and others are off according to the venue's fixed setup policy.

## Possible Strategies
1. **Verify Attributes**: Confirm `breakout_groups` and `presentation` are true.
2. **Apply Policy Rules**:
   - **Breakout Groups (true)**: Turn on `b`, `d`; turn off `f`, `y`.
   - **Presentation (true)**: Turn on `x`, `b`; turn off `f`, `x`.
3. **Adjust Devices**: Compare current state (`a`, `b`, `d`, `e` on) with target state, setting switches one at a time.
4. **Final Check**: Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Use explicit rules for each attribute to determine device states. Apply rules in sequence, prioritizing "on" actions before "off" actions for conflicting devices.

## Execution Checklist
- **Check Initial State**: Confirm devices `a`, `b`, `d`, `e` are on.
- **Set `x`**: Use `set_device("x", true)` to turn on `x` (required for presentation).
- **Verify `x` State**: Ensure `x` is on after the toggle.
- **Set Other Devices**: If `f` or `y` are on, turn them off using `set_device("f", false)` or `set_device("y", false)`.
- **Confirm Completion**: Call `ready()` only when all required devices are on and others are off.

## Cautions
- **Conflict Resolution**: If a device is required to be on and off by different rules (e.g., `x`), prioritize "on" rules first. For example, turn on `x` before applying rules to turn it off.
- **Feedback Loop**: Verify device states after each `set_device` call to ensure alignment with the target configuration.
- **Reserve `ready()`**: Call `ready()` only after all adjustments are confirmed, leaving one call for final submission.

Current observations and environment feedback always override this skill.