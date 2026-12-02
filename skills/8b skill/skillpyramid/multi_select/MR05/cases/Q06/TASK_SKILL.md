# Room Setup for Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for breakout groups and remote attendees by adjusting device states according to the venue's fixed setup policy.

## Possible Strategies
1. Verify `breakout_groups` and `remote_attendees` attributes
2. Enforce device states from `device-configuration-breakout-groups` (a/b on, d/x off)
3. Handle remote attendees by ensuring critical devices are active
4. Confirm all required devices are on and others are off

## Retrieved Lessons
- **device-configuration-breakout-groups**: Always activate devices a and b, deactivate d and x when breakout_groups = true
- **multi-select-mr05-r18**: For remote attendees, ensure device c is off (even if not explicitly mentioned in this case)

## Execution Checklist
- **Verify attributes**: Confirm `breakout_groups = true` and `remote_attendees = true`
- **Check initial state**: Devices a and x are already on
- **Turn off x**: Use `set_device("x", false)` to deactivate (was initially on)
- **Turn on b**: Use `set_device("b", true)` to activate (was initially off)
- **Verify final state**: 
  - Required devices: a (on), b (on)
  - Non-target devices: d (off), x (off)
  - No other devices should be on
- **Call ready()**: When all device states match the target configuration

## Cautions
- **Device conflicts**: If x is already on, turning it off may require explicit action
- **State verification**: Always confirm final device states before calling `ready()`
- **Order matters**: Adjust devices one at a time and verify the updated list after each change

Current observations and environment feedback always override this skill.