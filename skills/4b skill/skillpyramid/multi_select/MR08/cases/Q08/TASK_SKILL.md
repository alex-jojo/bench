# Room Setup for Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting based on booking attributes and device catalog rules.

## Possible Strategies
1. Analyze booking attributes to determine required devices.
2. Apply device configuration policy based on attributes.
3. Adjust switches sequentially to achieve the target state.
4. Confirm room readiness by calling `ready()`.

## Retrieved Lessons
- **multi-select-mr08-r14**: When breakout_groups is false, y must be off.
- **multi-select-mr08-r08**: For training and large meetings with remote attendees, a and b are required. However, since training and remote_attendees are false, this rule does not apply.
- **multi-select-mr08-r12**: When training and presentation are true, a, b, c, d, e are on. Since training and presentation are false, this rule does not apply.
- **multi-select-mr08-r11**: For training and breakout_groups true, a, b, c, d, e, f are on. Since training is false, this rule does not apply.

## Execution Checklist
1. **Check y**: If y is on, turn it off (required when breakout_groups is false).
2. **Check f**: If f is on, turn it off (not required in this configuration).
3. **Check c**: If c is on, turn it off (not required in this configuration).
4. **Check a**: If a is off, turn it on (required for large meetings).
5. **Check d**: If d is off, turn it on (required for large meetings).
6. Call `ready()` when all required devices are on and non-essential devices are off.

## Cautions
- Limited call count (12): Ensure each switch adjustment is necessary.
- Avoid redundant toggles: Only adjust devices that are not in their target state.
- Verify final state: Confirm all required devices are on and non-essential devices are off before calling `ready()`.
- Current observations and environment feedback always override this skill.