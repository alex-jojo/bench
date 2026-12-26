# Setup Meeting Room Based on Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a large meeting with training, ensuring devices are on when required and off when not, based on the booking attributes.

## Possible Strategies
Evaluate devices based on booking attributes (training, large_meeting) and adjust their states using the set_device tool. Confirm readiness with ready() when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr10-r11**: Devices `c` and `f` are required for training and large_meeting.
- **multi-select-mr10-r18**: Device `e` is required for breakout_groups, but since breakout_groups is false, it should be off.
- **multi-select-mr10-r03**: Device `y` is required for remote_attendees or breakout_groups, but since remote_attendees is false, it should be off.

## Execution Checklist
1. **Check device `e`**: If it is on, turn it off using `set_device("e", false)`.
2. **Check device `y`**: If it is on, turn it off using `set_device("y", false)`.
3. **Confirm readiness**: Call `ready()` to finalize the setup once all required devices are on and others are off.

## Cautions
- Do not override initial states if they already match the target.
- Ensure device IDs are valid and match the catalog.
- If the initial state already matches the target, call `ready()` immediately.
- Only use `set_device` for devices explicitly required by the attributes.