# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (training, large_meeting, breakout_groups) to ensure devices are in the correct state.

## Possible Strategies
1. **Identify required devices** based on booking attributes: 
   - Training (true) → devices a, b, c, d, e (training equipment)
   - Large meeting (true) → devices e, f (large-scale setup)
   - Breakout groups (false) → device f is off
   - Remote attendees (false) → device y is off
2. **Check current device states** against target states.
3. **Toggle devices** as needed to match the target state.
4. **Confirm room readiness** by calling ready() once all devices are correctly configured.

## Retrieved Lessons
- **multi-select-mr07-r08**: Training and large meeting require devices a, b, d, e to be on; f is off.
- **multi-select-mr07-r12**: Training and presentation (false) require devices a, b, c, e to be on; f, y off.
- **multi-select-mr07-r06**: Training requires devices a, b, c to be on; breakout groups (false) exclude f, y.

## Execution Checklist
1. **Check device a**: 
   - If off, turn it on (required for training).
2. **Check device b**: 
   - If off, turn it on (required for training).
3. **Check device c**: 
   - If off, turn it on (required for training).
4. **Check device d**: 
   - If off, turn it on (required for training and large meeting).
5. **Check device e**: 
   - Already on (required for training and large meeting).
6. **Check device f**: 
   - If on, turn it off (breakout groups is false).
7. **Check device y**: 
   - If on, turn it off (remote attendees is false).
8. **Call ready()** once all devices are in the correct state.

## Cautions
- Only toggle devices that are not already in the target state.
- Confirm that no device is unnecessarily turned on or off.
- If all devices start in the correct state, call ready() immediately.
- Do not assume device states beyond the initial observation.
- If the initial state matches the target, no action is needed.