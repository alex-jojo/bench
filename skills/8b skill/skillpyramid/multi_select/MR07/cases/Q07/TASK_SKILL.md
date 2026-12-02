# Configure Room for Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a training session by adjusting device states according to the booking attributes and policy rules.

## Possible Strategies
1. Identify required devices for training sessions based on policy rules.
2. Compare current device states with target states.
3. Adjust switches for mismatched devices.
4. Confirm all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr07-r19**: For training sessions, ensure device `e` is on and devices `d` and `y` are off. Device `f` must also be off.
- **multi-select-mr07-r11**: Training sessions require devices `b`, `d`, and `e` to be on. However, this rule is less applicable when breakout_groups is false.
- **enable-devices-a-b-for-breakout-groups**: Not applicable here as breakout_groups is false.

## Execution Checklist
1. **Check current device states**: Devices `c`, `e`, `f`, and `y` are on.
2. **Turn off device `f`**: Required by training policy to ensure it is off.
3. **Turn off device `y`**: Required by training policy to ensure it is off.
4. **Turn off device `c`**: Not required for training, so it should be off.
5. **Verify device `e` is on**: Already on, no action needed.
6. **Call ready()**: Confirm all required devices are on and others are off.

## Cautions
- Assumes the policy rules are consistent across episodes.
- May need to override initial states for training-specific requirements.
- If any device conflicts arise, prioritize the most specific policy rule applicable to the current booking attributes.

Current observations and environment feedback always override this skill.