

## Attribute-Driven Device Configuration
When processing a booking, first evaluate all five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). For each attribute, apply the corresponding device state rules from the fixed policy before any device operations. Each device's state depends on at most two attributes.

## Device Policy Enforcement
1. For each device, check if it's required by any combination of (presentation, remote_attendees, training, large_meeting, breakout_groups) attributes
2. Only toggle devices that match the policy's required state logic
3. After all changes, verify every device in the on-list matches the target state defined by the policy

## Final State Validation
Before calling ready(), cross-check the current on-list with the policy's expected target state for all devices. If any discrepancy exists, continue adjusting devices.

Process devices one at a time, confirming correction via reward feedback before proceeding to the next device.
