# Device Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, remote_attendees) to ensure necessary equipment is activated and others are deactivated.

## Possible Strategies
1. Identify devices required for breakout groups (a, b, f must be on; d, x must be off).
2. Activate devices for remote attendees (e.g., a, c may be required).
3. Deactivate devices not tied to breakout_groups or remote_attendees.
4. Confirm room readiness by calling `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Breakout groups (true):** Devices `a`, `b`, `f` must be on; `d`, `x` must be off (from multi-select-mr11-r15).
- **Remote attendees (true):** Devices `a` and `c` may be required for remote access (from multi-select-mr11-r12).
- **Policy constraints:** Devices may be required by up to two attributes; override initial states when attributes require changes.

## Execution Checklist
1. **Check device states:**
   - `x` is currently on (must be turned off).
   - `b` and `f` are currently off (must be turned on).
2. **Adjust devices:**
   - `set_device("x", false)` to turn off `x`.
   - `set_device("b", true)` to turn on `b`.
   - `set_device("f", true)` to turn on `f`.
3. **Confirm readiness:**
   - Ensure `a`, `b`, `f` are on; `d`, `x` are off.
   - Call `ready()` when complete.

## Cautions
- Avoid over-activating devices not tied to breakout_groups or remote_attendees.
- Verify device catalog mappings for accuracy.
- If `calls_left` reaches zero, ensure all required devices are on before calling `ready()`.
- Current observations and environment feedback always override this skill.