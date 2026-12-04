# Training Room Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure devices for training sessions according to the fixed setup policy, ensuring only required devices remain on.

## Possible Strategies
1. Identify devices required for training sessions based on attributes
2. Adjust device f state using breakout_groups delegation rules
3. Verify all non-required devices are powered off
4. Confirm setup with ready() call

## Retrieved Lessons
- **multi-select-mr08-r19**: Device e/y state adjustments for training scenarios
- **multi-select-mr08-r04**: Training-specific device configuration patterns
- **breakout-groups-device-f-on**: Device f state delegation logic

## Execution Checklist
1. Check current booking attributes: training is true, breakout_groups is false
2. For training sessions:
   - Ensure device e remains on (already on in initial state)
   - Ensure device f remains on (already on in initial state)
   - Turn off device c (initially on, presentation is false)
   - Turn off device y (initially on, not required for training)
3. Verify all other devices are off (none specified in initial observation)
4. Call ready() when all required devices are on and others are off

## Cautions
- No explicit device catalog available for verification
- Breakout_groups is false but may influence device f state in some policies
- Initial device states may conflict with training policy (e.g., device c is on when presentation is false)

Current observations and environment feedback always override this skill.