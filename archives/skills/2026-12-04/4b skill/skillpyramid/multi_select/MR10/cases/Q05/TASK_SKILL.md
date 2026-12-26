# Device Configuration for Remote Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure the meeting room for a booking with remote attendees, ensuring devices are on/off based on the booking attributes and policy.

## Possible Strategies
1. Identify devices required by the `remote_attendees` attribute.
2. Adjust device states to match the policy's requirements.
3. Turn off non-essential devices not required by any attributes.
4. Confirm readiness with `ready()`.

## Retrieved Lessons
- **device-config-policy-attr-driven**: Map booking attributes to device states, ensuring devices are on/off based on up to two relevant attributes.
- **multi-select-mr10-r20**: In scenarios with `remote_attendees: true` and `breakout_groups: false`, devices `a`, `b`, `d`, `f` are required to be on, while `x` and `y` are not.

## Execution Checklist
1. **Check current device states**: The initial on-list is `["a", "x"]`.
2. **Turn off `x`**: `x` is not required for remote attendees (as per policy and historical evidence).
3. **Confirm `a` is on**: Already on, no action needed.
4. **Turn off other devices**: `b`, `d`, `f` are not required (breakout_groups is false, no other attributes apply).
5. **Call `ready()`**: All required devices are on, others are off.

## Cautions
- Only `remote_attendees` is relevant here; other attributes are false.
- Verify device IDs match the catalog.
- If `x` is initially on, it must be turned off despite the initial state.
- Do not assume devices are required by attributes not explicitly tested in the trajectory.