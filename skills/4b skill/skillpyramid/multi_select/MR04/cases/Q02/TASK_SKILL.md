# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room according to booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) using policy rules to determine required device states.

## Possible Strategies
1. Analyze booking attributes to identify required devices.
2. Apply policy rules to determine which devices should be on/off.
3. Adjust device states to match the target configuration.
4. Confirm the room is ready by calling `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **Device Configuration Based on Booking Attributes**: Map attributes to device states using policy rules (e.g., presentation requires devices `a` and `e`).
- **Provisional Skill: Setup for Presentation and Remote Attendees**: Devices `a`, `b`, `c`, and `d` are required when presentation and remote_attendees are true.
- **Provisional Skill: Setup for Training and Large Meeting**: Devices `a`, `b`, `d`, `e`, `f` are required when training and large_meeting are true.

## Execution Checklist
1. **Check booking attributes**: 
   - `presentation` is true, `remote_attendees` is false, `training` is false, `large_meeting` is false, `breakout_groups` is false.
2. **Determine required devices**:
   - `presentation` true → `a`, `e` must be on.
   - `training` false → no training-specific devices.
   - `large_meeting` false → no large-scale devices.
   - `breakout_groups` false → no group-specific devices.
   - `remote_attendees` false → no remote devices.
3. **Verify initial device states**:
   - Devices `a`, `b`, `d`, `e` are already on.
   - Based on policy, `a` and `e` are required for presentation. `b` and `d` may be required for presentation (as per multi-select-mr04-r12).
4. **Confirm readiness**:
   - All required devices (`a`, `b`, `d`, `e`) are on.
   - No unnecessary devices are on (e.g., `c`, `f`, `x`, `y` are off).
   - Call `ready()` immediately since the initial state matches the target configuration.

## Cautions
- Only adjust devices if they are not already in the correct state.
- Ensure no device is left on unnecessarily (e.g., `c`, `f`, `x`, `y` are off).
- If the initial state does not match the target, adjust devices one at a time and verify the updated on-list.
- Always call `ready()` once the room is confirmed to be ready.