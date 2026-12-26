# Room Setup for Breakout Groups with Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with breakout groups and remote attendees by applying attribute-based device state rules.

## Possible Strategies
1. Identify required devices based on `breakout_groups` and `remote_attendees` attributes
2. Check current device states against target configuration
3. Activate required devices and deactivate others
4. Confirm room readiness using `ready()` when all conditions are met

## Retrieved Lessons
- **Device Constants**: Devices `a` and `d` are always required for breakout groups (from `room-setup-training-breakout-groups`)
- **Remote Attendees**: Additional devices may be required for remote attendees (from `room-setup-large-meeting-remote`)
- **State Overrides**: Explicitly turn off devices that were initially on but should be off (like `x` from `multi-select-mr04-r17`)

## Execution Checklist
- **Initial Check**: Verify current device states (`a`, `x` are on)
- **Device `x`**: Turn off if it should be off based on attributes
- **Device `a`**: Ensure it remains on (always required)
- **Device `d`**: Turn on if it was off
- **Other Devices**: Turn off any not required by attributes
- **Final Check**: Call `ready()` only when all required devices are on and others are off

## Cautions
- Assumes `a` and `d` are always required for breakout groups
- May need to override initial states for devices like `x`
- No explicit rules for devices `b`, `c`, or `e` - follow policy defaults
- If untested conditions affect success, they remain unaddressed

Current observations and environment feedback always override this skill.