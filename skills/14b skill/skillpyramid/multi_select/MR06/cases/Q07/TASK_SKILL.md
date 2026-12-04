# Meeting Room Training Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement room setup policy for training sessions, ensuring required devices are on and others are off, with special handling for breakout groups when applicable.

## Possible Strategies
1. Evaluate booking attributes (training=true, breakout_groups=false)
2. Apply training-specific device configuration rules
3. Verify all required devices are on and non-required devices are off
4. Call ready() when configuration matches policy

## Retrieved Lessons
- breakout-group-device-configuration: Provides device configuration logic for breakout group scenarios, though not directly applicable here since breakout_groups is false
- multi-select-mr06-r12: Defines training-specific rules to turn on b and e, and turn off f and y when breakout_groups is false
- multi-select-mr06-r20: Requires turning off x and y when large_meeting is false

## Execution Checklist
1. Confirm current booking attributes: training=true, breakout_groups=false, large_meeting=false
2. Ensure devices a and b are on (if not already on)
3. Ensure devices f and y are off (turn off if currently on)
4. Verify devices x is off (if not already off)
5. Confirm no other devices are on beyond a, b, c, e
6. Call ready() when all required devices are on and others are off

## Cautions
- Requires explicit device-policy mapping not directly provided in context
- Assumes standard training room configuration patterns from retrieved skills
- Must handle device state changes one at a time using set_device
- Verify device states after each change to avoid conflicts

Current observations and environment feedback always override this skill.