# Configure Room for Training in Large Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure devices required for training and large meetings are on, while turning off non-required devices, using inferred policy from historical data.

## Possible Strategies
Determine device states based on training and large_meeting attributes, using patterns from retrieved skills that handle training scenarios and breakout group logic as reference.

## Retrieved Lessons
- **multi-select-mr04-r07**: Breakout group handling logic for training scenarios (devices a, b, d on; e off when breakout_groups is true)
- **multi-select-mr04-r12**: Device configuration patterns for large meetings with training (device b on when training is true; device d on when presentation is true)
- **multi-select-mr04-r15**: State adjustment strategies for room setup (devices a, b, e on when training and large_meeting are true)

## Execution Checklist
1. Confirm booking attributes: training = true, large_meeting = true
2. Check current on-list: [c, e, f, y]
3. Turn on devices **a, b, d** if not already on (based on training and large_meeting patterns)
4. Turn off devices **c, f, y** if they are on (non-required devices for this configuration)
5. Ensure device **e** remains on (consistent with training scenarios)
6. Call `ready()` when all required devices are on and others are off

## Cautions
- Policy details are not explicitly provided, requiring inference from historical data
- Device catalog specifics are not available in current context
- Must avoid assumptions about device functions not mentioned in reference material

Current observations and environment feedback always override this skill.