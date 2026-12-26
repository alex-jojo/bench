# Meeting Room Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Device configuration for meetings with breakout groups and presentations in MR12.

## Possible Strategies
Determine required devices based on breakout_groups and presentation attributes using the device catalog and policy rules. Enable each required device once and confirm room readiness.

## Retrieved Lessons
- **device-requirement-attributes** provides a workflow to identify devices based on attributes like breakout_groups and presentation.
- **multi-select-mr12-r06** shows that projector (c) and shared whiteboard (f) are required for breakout/presentation contexts.
- **multi-select-mr12-r20** confirms main lighting (a) is essential for room setup.

## Execution Checklist
1. **Enable Main lighting (a)** - Always required regardless of other attributes.
2. **Enable Projector (c)** - Required when `presentation` is true.
3. **Enable Shared whiteboard link (f)** - Required when `breakout_groups` is true.
4. **Confirm no extra devices** - Avoid enabling unnecessary devices like `b`, `d`, `e`, `x`, or `y` since `large_meeting`, `remote_attendees`, and `training` are false.
5. **Call ready()** - Confirm the room is ready after enabling required devices.

## Cautions
- Do not assume device requirements based solely on device names; verify against policy and attributes.
- Avoid enabling unnecessary devices as they cause task failure.
- Confirm the final on-list matches the exact required devices before calling ready().

Current observations and environment feedback always override this skill.