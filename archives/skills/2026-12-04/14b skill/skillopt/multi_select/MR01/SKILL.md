

## Evaluate Booking Attributes
1. Analyze the booking's fact definitions (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine device requirements
2. For each device, check if it should be on/off based on the setup policy using at most two attributes

## Apply Setup Policy
1. Use the policy rules to determine required state for each device
2. Compare current device state with target state from policy
3. Only toggle devices that need to change state according to the policy

## Verification Protocol
Before calling ready(), verify that:
1. All required devices are on
2. All non-required devices are off
3. The final on-list matches the target state derived from the policy and booking attributes.

## Device Configuration Strategy
Always adjust one device at a time, verifying the updated state through the on-list before proceeding to the next change.
