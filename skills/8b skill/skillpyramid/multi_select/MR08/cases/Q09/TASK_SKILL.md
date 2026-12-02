# Meeting Room Setup Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room based on booking attributes (large_meeting, training, breakout_groups) and current device states, ensuring all required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes: large_meeting (true), training (true), breakout_groups (false)
2. Identify target device states using setup policy:
   - Turn on device `d` when `large_meeting` is true (from multi-select-mr08-r18)
   - Turn off device `c` when `large_meeting` is true (from multi-select-mr08-r18)
   - Leave devices `e` and `f` on as they are explicitly required for training (from multi-select-mr08-r04 and r13)
   - Leave device `y` on as breakout_groups is false (no requirement to turn it off)
3. Adjust devices from current state to target state
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **multi-select-mr08-r18**: When `large_meeting` is true, device `d` must be on and device `c` must be off.
- **multi-select-mr08-r04**: When `training` is true, devices `e` and `f` should remain on.
- **multi-select-mr08-r13**: When `training` is true, device `e` should remain on.
- **multi-select-mr08-r11**: When `training` is true and `breakout_groups` is false, device `y` should remain on.

## Execution Checklist
1. **Check device `d`**: If off, call `set_device('d', true)`
2. **Check device `c`**: If on, call `set_device('c', false)`
3. **Verify devices `e` and `f`**: Ensure they remain on (no action needed if already on)
4. **Verify device `y`**: Ensure it remains on (no action needed if already on)
5. **Call `ready()`** when all required devices are on and others are off

## Cautions
- Avoid turning off devices not explicitly required by the policy
- Ensure only the necessary devices are adjusted to match the target state
- If device `d` is already on, no action is needed
- If device `c` is already off, no action is needed
- The final state must have all required devices on and others off

Current observations and environment feedback always override this skill.