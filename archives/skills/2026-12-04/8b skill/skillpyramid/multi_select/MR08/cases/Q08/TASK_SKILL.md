# Device Configuration for Large Meeting Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a large meeting (large_meeting: true) by determining required device states based on booking attributes and ensuring all required devices are on while others are off.

## Possible Strategies
1. **Identify required devices** for large_meeting using attribute-driven policies.
2. **Compare current device states** with the target configuration.
3. **Adjust switches one at a time** using `set_device` to match the target state.
4. **Call `ready()`** when all required devices are on and others are off.

## Retrieved Lessons
- **Large Meeting Rules**: 
  - When `large_meeting` is true, devices `b`, `c`, and `e` must be **on** (from `multi-select-mr08-r09`).
  - Device `f` should be **off** if not required by other attributes (from `multi-select-mr08-r18`).
  - Device `y` remains **on** unless explicitly required to be off by other attributes (no rule applies here).

## Execution Checklist
1. **Check device `b`**: 
   - If off, call `set_device("b", true)` to turn it on. 
2. **Check device `f`**: 
   - If on, call `set_device("f", false)` to turn it off. 
3. **Verify device `y`**: 
   - Leave it on as no rule requires it to be off for large_meeting. 
4. **Call `ready()`** after all adjustments to confirm the room is set up correctly.

## Cautions
- **Attribute Dependencies**: Ensure no conflicting rules (e.g., `breakout_groups` or `presentation`) override the large_meeting policy.
- **Initial State Assumptions**: The initial on-list may require minimal or extensive adjustments based on attribute interactions.
- **No Overlap**: Avoid applying rules from other scenarios (e.g., `remote_attendees`) unless explicitly required by the booking attributes.

Current observations and environment feedback always override this skill.