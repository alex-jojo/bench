# Setup Meeting Room MR12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room for a large meeting with training, ensuring devices are on/off based on booking attributes.

## Possible Strategies
1. **Identify Required Devices**: Training (true) and large_meeting (true) require specific devices (a, b, f). Breakout_groups (false) means no additional groups.
2. **Adjust Devices**: Turn on devices required by training and large_meeting, turn off others not required.
3. **Confirm Readiness**: Call `ready()` once all devices are correctly set.

## Retrieved Lessons
- **Training and large_meeting** require devices **a**, **b**, and **f** (from multi-select-mr12-r04).
- **Large meeting** may require **e** (from multi-select-mr12-r12).
- **Devices e and y** are not required in this setup (from multi-select-mr12-r04).

## Execution Checklist
1. **Check device a**: If off, set to `on`.
2. **Check device f**: If on, set to `off`.
3. **Check device y**: If on, set to `off`.
4. **Call ready()**: Once all adjustments are complete.

## Cautions
- Only adjust devices explicitly tied to booking attributes (training, large_meeting).
- Do not assume device c or d are required unless explicitly linked to attributes.
- Confirm device states match the final on-list from successful historical episodes.

Current observations and environment feedback always override this skill.