# Configure Large Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a large meeting by adjusting device states according to the policy, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify target device states based on `large_meeting: true` and other booking attributes
2. Compare with current on-list (c, e, f, y)
3. Adjust switches one at a time using `set_device` for each required change
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **multi-select-mr10-r09**: For `large_meeting: true`, turn on devices `a` and `c`, turn off `d` and `x`. Device `b` is always on.
- **multi-select-mr10-r11**: For `large_meeting: true`, ensure devices `d` and `e` are on (but this conflicts with r09; prioritize r09 as more specific)
- **activate-a-b-deactivate-y**: Device `y` should be off for training sessions, but this is not directly applicable here

## Execution Checklist
1. **Check `large_meeting` attribute**: Confirmed true
2. **Verify current on-list**: Devices `c`, `e`, `f`, `y` are on
3. **Adjust device `a`**: Turn on if off (initial state: off)
4. **Adjust device `b`**: Turn on if off (initial state: off)
5. **Adjust device `d`**: Turn off if on (initial state: off, no action needed)
6. **Adjust device `x`**: Turn off if on (initial state: off, no action needed)
7. **Adjust device `e`**: Turn off if on (initial state: on)
8. **Adjust device `f`**: Turn off if on (initial state: on)
9. **Adjust device `y`**: Turn off if on (initial state: on)
10. **Call `ready()`** when all required devices are on and others are off

## Cautions
- Prioritize rules from `multi-select-mr10-r09` as it directly addresses `large_meeting`
- Device `y` is explicitly off in multiple skills but not directly required here
- Ensure no other devices (like `d` or `x`) are left on unintentionally
- If `calls_left` reaches 0 before completion, prioritize critical devices first

Current observations and environment feedback always override this skill.