# Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with breakout groups and presentation, ensuring devices are on/off according to the fixed setup policy.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Turn on devices required by these attributes.
3. Turn off all other devices not required by any attribute combination.
4. Confirm readiness with `ready()`.

## Retrieved Lessons
- **Breakout Groups (true)**: Devices `e` and `f` must be off (from multi-select-mr02-r03).
- **Presentation (true)**: Device `a` must be on (from multi-select-mr02-r03).
- **Device `b`**: Always on regardless of attributes (from multi-select-mr02-r03).
- **Device `d`**: Not required by any attribute combination and must be off.

## Execution Checklist
1. Check if device `e` is on. If yes, turn it off using `set_device('e', false)`.
2. Check if device `d` is on. If yes, turn it off using `set_device('d', false)`.
3. Ensure no other devices are on unless required by the policy.
4. Call `ready()` once all required devices are on and others are off.

## Cautions
- Initial state may already match target; avoid redundant calls.
- Verify device catalog mappings for attribute-device relationships.
- If device `d` or `e` is already off, no action is needed.
- Always confirm the final state matches the policy before calling `ready()`.

Current observations and environment feedback always override this skill.