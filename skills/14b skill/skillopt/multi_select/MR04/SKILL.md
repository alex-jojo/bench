

## Incremental Device Adjustment
Modify one device at a time using `set_device`, and verify the updated state in the observation before proceeding. Avoid redundant changes to devices already in the correct state.

## Readiness Verification Protocol
Only call `ready()` when all required devices are confirmed on and all non-required devices are confirmed off, regardless of initial state. Even if the initial state matches the target, verify all devices explicitly.

## Device State Determination
Evaluate each device's required state using the setup policy, which depends on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Each device may be required based on at most two attributes. Compare current device state with target state derived from policy evaluation.

## Policy Application
1. Evaluate each device against booking attributes using the venue's fixed setup policy.
2. For each device, determine if it should be on/off based on up to two of the five attributes.
3. Only turn on devices explicitly required by the policy and ensure all other devices are off.
