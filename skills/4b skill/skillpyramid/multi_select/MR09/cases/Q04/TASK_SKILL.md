# Device Setup for Remote Breakout with Presentation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices based on booking attributes: breakout groups (true), remote attendees (true), and presentation (true). Ensure required devices are on and others are off.

## Possible Strategies
1. Identify devices required by breakout groups, remote attendees, and presentation.
2. Adjust devices sequentially based on policy rules.
3. Confirm readiness after all adjustments.

## Retrieved Lessons
- **device-setup-policy-based-on-booking-attributes**: Maps attributes to device states (e.g., breakout groups → devices d, x; presentation → devices a, c, e, f).
- **multi-select-mr09-r10**: Devices a, c, e, f must be on; x must be off.

## Execution Checklist
1. **Check device c**: If off, set to on (required by breakout and presentation).
2. **Check device f**: If off, set to on (required by remote and breakout).
3. **Check device b**: If on, set to off (not required by any attributes).
4. **Check device d**: If on, set to off (not required by any attributes).
5. Call `ready()` once all required devices are on and others are off.

## Cautions
- Only adjust devices explicitly required by attributes.
- Verify that no device is toggled unnecessarily.
- Ensure the final on-list matches the target state derived from attributes.