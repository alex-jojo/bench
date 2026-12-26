# Device Configuration Policy for MR10 Meeting Room

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room based on booking attributes (breakout_groups, large_meeting, presentation, remote_attendees, training) to ensure devices are on/off according to the fixed policy.

## Possible Strategies
1. Map booking attributes to required devices using the device-config-policy-attr-driven skill.
2. Adjust devices x and y based on policy requirements.
3. Toggle other devices to match the target state derived from the booking attributes.
4. Confirm readiness via the `ready()` call.

## Retrieved Lessons
- **device-config-policy-attr-driven**: Maps attributes to device states (e.g., breakout_groups → devices b, d, f on; training → device a on).
- **multi-select-mr10-r20**: Confirms that breakout_groups (true) requires devices b, d, f to be on, while remote_attendees (true) does not require x or y to be on.

## Execution Checklist
1. **Check device x**: If on, turn it off (per policy, not required for this booking).
2. **Check device y**: If on, turn it off (per policy, not required for this booking).
3. **Check device a**: If off, turn it on (required by training and presentation).
4. **Check device b**: If off, turn it on (required by breakout_groups and training).
5. **Check device d**: If off, turn it on (required by breakout_groups).
6. **Check device f**: If off, turn it on (required by breakout_groups).
7. **Call ready()**: Confirm all required devices are on and non-required devices are off.

## Cautions
- Only toggle devices required by up to two attributes (e.g., a is required by training and presentation).
- If initial state matches target (e.g., x and y are off, a, b, d, f are on), call `ready()` immediately.
- Avoid toggling devices beyond policy constraints. If a device is already in the correct state, do not reconfigure it.
- The final `ready()` call must be reserved for the last step, even if the room is already ready.