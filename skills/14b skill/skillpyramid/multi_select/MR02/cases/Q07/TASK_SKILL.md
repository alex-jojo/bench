# Meeting Room Training Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply room configuration rules for training sessions, adjusting device states based on booking attributes and policy.

## Possible Strategies
1. Analyze booking attributes to determine required device states
2. Adjust devices to match policy requirements for training sessions
3. Confirm readiness by calling `ready()` when configuration is complete

## Retrieved Lessons
- When `training` is true and `breakout_groups` is false, devices `a` and `c` should be on (from multi-select-mr02-r12)
- Devices `f` and `y` should be turned off when `training` is true and `breakout_groups` is false (from multi-select-mr02-r12)
- Initial device states must be adjusted to match policy requirements for training sessions

## Execution Checklist
1. Check current device states from initial observation
2. If `training` is true and `breakout_groups` is false:
   a. Ensure device `a` is on
   b. Ensure device `c` remains on
   c. Turn off devices `e`, `f`, and `y`
3. Confirm all required devices are on and others are off
4. Call `ready()` to confirm room readiness

## Cautions
- Policy rules are inferred from historical patterns rather than explicit definitions
- Breakout group configuration is not required in this scenario
- Initial device states may conflict with training requirements and must be adjusted accordingly

Current observations and environment feedback always override this skill.