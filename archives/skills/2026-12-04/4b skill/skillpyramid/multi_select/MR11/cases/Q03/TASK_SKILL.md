# Device Setup for Breakout Groups and Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes (breakout_groups, presentation) to ensure the room is ready for the event.

## Possible Strategies
1. Identify devices required by breakout_groups and presentation attributes.
2. Adjust devices from the initial on-list to match the target configuration.
3. Use the `set_device` tool to toggle devices as needed.
4. Call `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Breakout Groups (true):** Devices `a`, `b`, and `f` must be on (from multi-select-mr11-r15).
- **Presentation (true):** Devices `a`, `b`, and `c` must be on (from multi-select-mr11-r12).
- **Combined Requirements:** Devices `a`, `b`, `c`, and `f` must be on for this booking.
- **Excluded Devices:** `d` and `e` should be off as they are not required by the attributes.

## Execution Checklist
1. **Check Initial State:** Devices `a`, `b`, `d`, `e` are on (from initial observation).
2. **Turn Off Unneeded Devices:** 
   - `d` is on but should be off (not required by breakout_groups or presentation).
   - `e` is on but should be off (not required by attributes).
3. **Turn On Required Devices:** 
   - `c` is off but should be on (required by presentation).
   - `f` is off but should be on (required by breakout_groups).
4. **Confirm Final State:** All required devices (`a`, `b`, `c`, `f`) are on, and all others (`d`, `e`) are off.
5. **Call `ready()`** to confirm the room is ready.

## Cautions
- Only use `set_device` and `ready()` tools.
- Do not toggle devices already in the correct state.
- Verify the final on-list matches the target configuration before calling `ready()`.
- The initial state may already match the target, so avoid unnecessary toggles.

Current observations and environment feedback always override this skill.