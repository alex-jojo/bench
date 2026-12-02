# Setup Meeting Room Based on Booking Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room according to booking attributes (breakout_groups, presentation, remote_attendees) and confirm readiness.

## Possible Strategies
1. Identify required devices based on booking attributes.
2. Adjust device states to match policy requirements.
3. Call ready() when all devices are correctly configured.

## Retrieved Lessons
- **device-configuration-based-on-booking-attributes**: Map attributes to device states using policy rules.
- **multi-select-mr04-r16**: When presentation and remote_attendees are true, devices a, b, c, d should be on.
- **multi-select-mr04-r09**: Breakout groups and presentation require devices a, b, e to be on.

## Execution Checklist
- **Check current on-list**: Devices a, b, d, e are already on.
- **Verify required devices**: 
  - Breakout groups (true): a, b, d are on.
  - Presentation (true): a, e are on.
  - Remote attendees (true): b is on.
- **Confirm no unnecessary devices**: c and x are off (as per policy).
- **Call ready()**: All required devices are on, others are off. No adjustments needed.

## Cautions
- Only adjust devices if they are required by up to two attributes.
- Do not toggle devices that are already in the correct state.
- Always confirm the final on-list matches the target state before calling ready().