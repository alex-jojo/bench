# Configure Room for Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes like breakout groups and presentation, ensuring all required devices are on and others are off.

## Possible Strategies
1. Determine required devices using booking attributes (breakout_groups, presentation).
2. Compare current device states with target configuration.
3. Adjust switches to match target configuration.
4. Confirm room readiness by calling `ready()`.

## Retrieved Lessons
- Use `set_device(device, on)` to toggle switches based on attribute rules.
- Prioritize `large_meeting` over `remote_attendees` for conflicting device states.
- Always-on devices (e.g., 'a', 'b') remain unchanged unless explicitly required by attributes.

## Execution Checklist
- **Check Device 'c'**: On if `presentation` is true. Current state: off → set to on.
- **Check Device 'f'**: On if `breakout_groups` is true. Current state: off → set to on.
- **Check Device 'x'**: On if neither `remote_attendees` nor `large_meeting` is true. Current state: off → set to on.
- **Verify All Devices**: Ensure required devices (a, b, c, d, e, f, x) are on; others are off.
- **Call `ready()`**: Confirm room readiness after all adjustments.

## Cautions
- Avoid redundant toggles: Setting a switch to its current state has no effect.
- Reserve one call for `ready()` to finalize the setup.
- If all switches start correct, call `ready()` immediately without adjustments.
Current observations and environment feedback always override this skill.