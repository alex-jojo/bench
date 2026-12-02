# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room devices according to the booking attributes: breakout groups, presentation, and remote attendees. Ensure all required devices are on, and others are off before calling `ready()`.

## Possible Strategies
1. **Map booking attributes to device requirements** using the provided policy and historical patterns.
2. **Adjust device states** one at a time using `set_device()` to match the target configuration.
3. **Verify the final state** with `ready()` once all required devices are on and others are off.

## Retrieved Lessons
- **Breakout groups (true)**: Devices `b`, `c`, `f` are required (from multi-select-mr03-r13).
- **Presentation (true)**: Devices `a`, `b`, `d` are required (from multi-select-mr03-r17).
- **Remote attendees (true)**: Devices `d`, `e`, `f` are required (from multi-select-mr03-r05).
- **Large meeting (false)**: No additional devices are required.
- **Training (false)**: No devices are required beyond the above.

## Execution Checklist
1. **Check device `c`**: 
   - If `c` is not required (as per breakout groups and remote attendees), turn it off.
   - **Action**: `set_device("c", false)`.

2. **Check device `e`**:
   - If `e` is required for remote attendees, turn it on.
   - **Action**: `set_device("e", true)`.

3. **Verify all required devices**:
   - `a`, `b`, `d`, `e`, `f` must be on.
   - `c` must be off.

4. **Call `ready()`** once all devices are in the correct state.

## Cautions
- Only adjust devices that are not already in the correct state.
- Do not toggle devices that are explicitly required by the policy (e.g., `a`, `b`, `d`, `f`).
- If the initial state matches the target configuration, call `ready()` immediately.
- Ensure no device is toggled unnecessarily to avoid invalid calls.

Current observations and environment feedback always override this skill.