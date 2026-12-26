# Device Configuration for Breakout and Remote

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a meeting with breakout groups and remote attendees, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices affected by breakout_groups and remote_attendees.
2. Apply policy rules to determine target states for each device.
3. Adjust devices from current state to target state.
4. Confirm room is ready.

## Retrieved Lessons
- **Breakout groups (true)** require devices `a`, `b`, and `f` to be on, while `d` and `x` should be off.
- **Remote attendees (true)** require devices `a`, `b`, `c`, and `d` to be on.
- Combining both attributes, devices `a`, `b`, `c`, `d`, and `f` should be on, while `x` and `d` (if conflicting) should be off.

## Execution Checklist
1. **Turn off device x** (required by breakout_groups to be off).
2. **Turn on device b** (required by remote_attendees to be on).
3. **Turn on device c** (required by remote_attendees to be on).
4. **Turn on device d** (required by remote_attendees to be on).
5. **Turn on device f** (required by breakout_groups to be on).
6. Call `ready()` once all adjustments are complete.

## Cautions
- Only adjust devices explicitly required by the booking attributes (breakout_groups and remote_attendees).
- Do not assume values for other attributes (presentation, training, large_meeting) since they are false.
- Ensure no device is toggled beyond necessary for attribute requirements.
- Verify final state matches the target configuration derived from attributes.