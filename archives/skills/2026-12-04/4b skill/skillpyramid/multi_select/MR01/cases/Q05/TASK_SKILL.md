# Room Setup for Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a meeting room for a booking with remote attendees, ensuring devices are on based on booking attributes and initial states.

## Possible Strategies
1. **Identify required devices** based on booking attributes (remote_attendees is true).
2. **Check current device states** and adjust as needed.
3. **Turn off devices not required** by any attribute.
4. **Confirm readiness** with `ready()`.

## Retrieved Lessons
- **room-setup-policy-based-on-booking-attributes**: Devices are required based on at most two attributes. Remote attendees may require specific devices (e.g., `a`).
- **multi-select-mr01-r05**: Remote attendees and breakout groups may require devices like `a` and `b`, but breakout groups are false here.
- **multi-select-mr01-r20**: Training with remote attendees requires devices `a`, `c`, and `e`, but training is false here.

## Execution Checklist
- **Check if remote_attendees (true) requires any devices**: Based on policy, `a` is likely required (already on).
- **Verify initial devices**: `a` and `x` are on. `x` is not tied to any attribute, so it should remain on.
- **Turn off devices not required**: No devices are required beyond `a` (since training and breakout groups are false).
- **Call `ready()`** once all required devices are on and others are off.

## Cautions
- Device `x` is not tied to any attribute and remains on as per initial state.
- Only `a` is required for remote attendees, so no other devices need to be adjusted.
- Ensure `ready()` is called exactly once after confirming all devices are in the correct state.