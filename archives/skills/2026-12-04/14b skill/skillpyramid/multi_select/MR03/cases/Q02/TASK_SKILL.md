# Meeting Room Presentation Setup

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a presentation meeting (presentation=true) by applying the fixed policy derived from booking attributes and historical data.

## Possible Strategies
1. Evaluate the booking attributes (presentation=true, others=false) against policy rules derived from historical trajectories.
2. Apply attribute-specific device state rules (e.g., "turn on a, b, d, e when presentation=true").
3. Confirm readiness by ensuring all required devices are on and others are off.

## Retrieved Lessons
- **device-configuration-booking-attributes**: Device states are determined by evaluating combinations of booking attributes (e.g., presentation) against a fixed policy.
- **multi-select-mr03-r09**: When presentation=true and large_meeting=true, devices a, b, c, e are required. This suggests that presentation=true may require similar devices, though large_meeting=false in this case.

## Execution Checklist
1. **Verify booking attributes**: Confirm presentation=true, remote_attendees=false, training=false, large_meeting=false, breakout_groups=false.
2. **Apply policy rules**: Based on historical data, devices a, b, d, e are likely required when presentation=true. No other devices should be on.
3. **Check current state**: The initial on-list is [a, b, d, e], which matches the expected target state for presentation=true.
4. **Call ready()**: Since the current state already matches the target, call ready() immediately to confirm the room is ready.

## Cautions
- The policy for presentation=true alone is inferred from limited historical data; further validation may be needed.
- Avoid changing devices that are already in the correct state (e.g., a, b, d, e).
- Respect the 12-call limit by calling ready() immediately when the target state is achieved.

Current observations and environment feedback always override this skill.