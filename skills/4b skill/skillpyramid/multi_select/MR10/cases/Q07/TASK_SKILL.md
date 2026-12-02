# Setup Training Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session with specific device states based on booking attributes.

## Possible Strategies
1. Identify required devices using booking attributes (training: true, breakout_groups: false, etc.).
2. Validate current device states against the target configuration.
3. Use `set_device` to toggle devices as needed and call `ready()` when complete.

## Retrieved Lessons
- **multi-select-mr10-r20**: Training and breakout groups require devices a, b, d, f to be on.
- **multi-select-mr10-r18**: Breakout groups require device e to be on, but this booking has breakout_groups: false, so e should be off.
- **multi-select-mr10-r11**: Training and large_meeting (false) require devices c and f to be on, but this booking has large_meeting: false, so c should be off.

## Execution Checklist
1. **Check device a**: If off, turn it on using `set_device("a", true)`.
2. **Check device b**: If off, turn it on using `set_device("b", true)`.
3. **Check device d**: If off, turn it on using `set_device("d", true)`.
4. **Check device c**: If on, turn it off using `set_device("c", false)`.
5. **Check device e**: If on, turn it off using `set_device("e", false)`.
6. **Check device y**: If on, turn it off using `set_device("y", false)`.
7. Call `ready()` once all devices are in the correct state.

## Cautions
- The policy allows devices to be required by up to two attributes; verify that device states align with the booking attributes.
- Initial device states may include legacy devices not governed by current attributes. Always confirm against environment feedback.
- If `set_device` fails (e.g., due to invalid device ID), skip the step and proceed to the next.
- Ensure `ready()` is called only once, even if the room is already correctly configured.