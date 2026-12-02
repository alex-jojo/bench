# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for meetings with remote attendees by applying attribute-based device state rules. Ensures all required devices are on and others are off.

## Possible Strategies
1. Identify required devices based on `remote_attendees: true` and other booking attributes
2. Verify current device states against policy requirements
3. Adjust switches for devices in incorrect states
4. Confirm room readiness when all requirements are met

## Retrieved Lessons
- **room-setup-large-meeting-remote**: Devices a, b, and e should be on when `remote_attendees` is true (even if `large_meeting` is false)
- **multi-select-mr04-r17**: Devices a, b, and d are activated for `remote_attendees` when `large_meeting` is true
- **room-setup-training-breakout-groups**: Devices a and d are always on for training sessions (but training is false here)

## Execution Checklist
1. **Check device states**:
   - Device `a` should be **on** (already on)
   - Device `x` should be **off** (initially on, needs adjustment)
   - Device `b` should be **on** (not currently on, needs activation)
   - Device `e` should be **on** (not currently on, needs activation)
   - Device `d` should be **on** (not currently on, needs activation)

2. **Adjust switches**:
   - If `x` is on, call `set_device("x", false)`
   - If `b` is off, call `set_device("b", true)`
   - If `e` is off, call `set_device("e", true)`
   - If `d` is off, call `set_device("d", true)`

3. **Confirm readiness**:
   - Call `ready()` only when all required devices are on and others are off

## Cautions
- Device `x` may require special handling if it's part of a different configuration rule
- Ensure no other attributes (like `training` or `breakout_groups`) inadvertently affect device states
- Verify device `d` is on if `large_meeting` or `training` attributes change in future configurations

Current observations and environment feedback always override this skill.