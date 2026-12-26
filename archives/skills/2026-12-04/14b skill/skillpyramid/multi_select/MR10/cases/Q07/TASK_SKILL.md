# Training Room Setup Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training sessions based on booking attributes, ensuring only required devices are on and others are off.

## Possible Strategies
1. Analyze booking attributes (training: true, breakout_groups: false, etc.)
2. Adjust devices based on retrieved lessons for training sessions
3. Verify all non-required devices are turned off
4. Confirm readiness with ready() call

## Retrieved Lessons
- From multi-select-mr10-r11: When training is true and breakout_groups is false, devices c, f, y should be turned off.
- From multi-select-mr10-r17: When breakout_groups is false, device e should be turned off.
- From multi-select-mr10-r16: Presentation/remote support logic not applicable here (presentation: false, remote_attendees: false).

## Execution Checklist
1. Check current on-list: [c, e, f, y]
2. Turn off device c if on (required for training with breakout_groups: false)
3. Turn off device e if on (required when breakout_groups: false)
4. Turn off device f if on (required for training with breakout_groups: false)
5. Turn off device y if on (required for training with breakout_groups: false)
6. Verify all non-required devices are off
7. Call ready() when configuration matches policy

## Cautions
- Avoid enabling breakout group devices (a, b) when breakout_groups is false
- Ensure no extraneous devices remain on after adjustments
- Verify readiness only after all required changes are made

Current observations and environment feedback always override this skill.