# Room Setup for Default Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the room based on the fixed setup policy when no attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) are active, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices that should be on/off based on policy for default conditions.
2. Verify current device states against target configuration.
3. Toggle switches one at a time while tracking remaining calls.
4. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Always Required Devices**: Based on `multi-select-mr09-r20`, devices `b`, `d`, and `f` are always required to be on regardless of attributes.
- **Initial State Adjustment**: The initial on-list includes `a`, `b`, `d`, `e`, but `f` is off and must be turned on.
- **Unrequired Devices**: Devices `a` and `e` are not required in the default state and must be turned off.

## Execution Checklist
1. **Check `f` State**: If `f` is off, call `set_device("f", true)`.
2. **Check `a` State**: If `a` is on, call `set_device("a", false)`.
3. **Check `e` State**: If `e` is on, call `set_device("e", false)`.
4. **Confirm Readiness**: Call `ready()` after adjusting all required devices.

## Cautions
- **Default Policy**: Ensure `b`, `d`, and `f` are on as they are always required.
- **Avoid Over-Adjustment**: Do not modify devices not specified in the policy (e.g., `c`, `x`, `y`).
- **Calls Left**: Reserve one call for the final `ready()` action.

Current observations and environment feedback always override this skill.