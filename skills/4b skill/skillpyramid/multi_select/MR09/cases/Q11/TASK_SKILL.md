# Setup for Large Meeting with Breakout Groups and Remote Attendees

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure a room for a large meeting with breakout groups and remote attendees, ensuring all required devices are on and others are off based on booking attributes.

## Possible Strategies
1. Identify devices required by booking attributes (training, breakout groups, large meeting, presentation, remote attendees).
2. Adjust devices from their initial state to match policy rules.
3. Confirm readiness by calling `ready()` when all required devices are on and others are off.

## Retrieved Lessons
- **multi-select-mr09-r10**: Devices a, c, e, f are required to be on (presentation, remote_attendees, training, large_meeting). Device x must be off.
- **multi-select-mr09-r03**: Devices a, b, c, d are required to be on (training, breakout groups). Devices f, y are off.
- **multi-select-mr09-r09**: Devices a, b, c are on (presentation, large_meeting). Devices d, x are off.
- **multi-select-mr09-r15**: Devices a, b, d are on (training, breakout groups). Devices f, x are off.

## Execution Checklist
1. **Turn off device x** (initially on) as it is not required by any attributes.
2. **Turn off device y** (initially on) as it is not required by any attributes.
3. **Turn on device a** (initially off) required by presentation and remote_attendees.
4. **Turn on device b** (initially off) required by training and breakout groups.
5. **Turn on device c** (initially off) required by presentation and remote_attendees.
6. **Turn on device d** (initially off) required by breakout groups.
7. **Turn on device e** (initially off) required by presentation and large_meeting.
8. **Turn on device f** (initially off) required by remote_attendees and training.
9. Call `ready()` when all required devices are on and non-required devices are off.

## Cautions
- Initial device states may already match the target; verify against policy rules.
- If a device is required by two attributes, ensure it is on. If not required by any, turn it off.
- Only call `ready()` once all adjustments are complete and the final state matches the policy.