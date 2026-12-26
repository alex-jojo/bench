# Meeting Room Setup Policy Enforcer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for large meetings with training sessions, ensuring required devices are on and others are off.

## Possible Strategies
1. Apply device configuration rules from retrieved skills for `training` and `large_meeting` attributes
2. Verify breakout group status is false to avoid conflicting configurations
3. Ensure only required devices remain on

## Retrieved Lessons
- multi-select-mr11-r02: Configures devices for training and large meetings while delegating breakout group setup
- multi-select-mr11-r07: Ensures device y is off under specific remote_attendees and large_meeting conditions
- multi-select-mr11-r08: Handles training, large meetings, and remote attendees with breakout group reuse

## Execution Checklist
1. Confirm `large_meeting` is true - ensure device **b** is on
2. Confirm `training` is true - ensure device **c** is on
3. Verify `breakout_groups` is false - no special configuration needed
4. Turn off all non-required devices: **e**, **f**, **y**
5. Call `ready()` when all required devices are on and others are off

## Cautions
- Requires explicit device policy rules for training and large_meeting attributes which are not fully specified in context
- Breakout_groups status may affect device requirements but is false in this case
- Must verify device states sequentially as only one switch can be set at a time

Current observations and environment feedback always override this skill.