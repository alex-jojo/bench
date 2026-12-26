# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices according to booking attributes (breakout groups, remote attendees) and ensure required devices are on while others are off.

## Possible Strategies
1. Identify required devices based on booking attributes.
2. Check current device states.
3. Adjust devices using `set_device` to match target states.
4. Confirm room is ready with `ready()`.

## Retrieved Lessons
- **Breakout groups (true)**: Devices `d`, `e`, `f` must be on.
- **Remote attendees (true)**: Devices `a`, `b` must be on.
- **Device `x`**: Not required in this scenario, so turn off.
- **Initial devices on**: `a`, `x` (only `a` is required).

## Execution Checklist
1. **Check device states**: 
   - `a` is already on (required).
   - `x` is on but not required → turn off.
   - `b`, `d`, `e`, `f` are off → turn on.
2. **Adjust devices**:
   - `set_device("b", true)`
   - `set_device("d", true)`
   - `set_device("e", true)`
   - `set_device("f", true)`
   - `set_device("x", false)`
3. **Confirm readiness**: Call `ready()` once all adjustments are complete.

## Cautions
- Only adjust devices based on explicit booking attributes.
- Do not assume device catalog details; rely on policy and attributes.
- If a device is initially on but not required, turn it off.
- Ensure `ready()` is called only once after all adjustments.