# Room Setup for Large Meetings with Training

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings with training sessions by applying attribute-based device state rules.

## Possible Strategies
1. Identify required devices based on `large_meeting` and `training` attributes
2. Adjust switches sequentially using `set_device` tool
3. Confirm all required devices are on and others are off

## Retrieved Lessons
- **room-setup-large-meeting-remote**: Use attribute-based rules for large meetings (e.g., turn off device `c`)
- **room-setup-training-breakout-groups**: Turn off device `e` if initially on for training sessions
- **set-device-states-by-attributes**: Apply rules linking device states to attributes (e.g., `training` → device `f` on)

## Execution Checklist
1. **Check device `c`**: Turn off if `large_meeting` is true (current state: on → action: `set_device("c", false)`)
2. **Check device `e`**: Turn off if `training` is true (current state: on → action: `set_device("e", false)`)
3. **Check device `y`**: Turn off as per training-specific rules (current state: on → action: `set_device("y", false)`)
4. **Check device `a`**: Turn on for large meetings (current state: off → action: `set_device("a", true)`)
5. **Check device `b`**: Turn on for large meetings (current state: off → action: `set_device("b", true)`)
6. **Call `ready()`** when all required devices match the target state

## Cautions
- Reserve final `ready()` call for confirmation
- Verify all device states even if initial observation shows some as on
- Follow attribute-specific rules for device configuration
- Avoid modifying devices not covered by the attribute rules