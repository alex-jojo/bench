

## Policy Application
For each device, determine its required state (on/off) by evaluating up to two booking attributes from: presentation, remote_attendees, training, large_meeting, breakout_groups. Use the fixed setup policy to decide if the device should be on, off, or state-independent.

## Device State Evaluation
Check each device's current state against the policy-derived target state. Only modify devices that do not match their required state. When multiple attributes apply, use the policy's defined precedence: training > breakout_groups > large_meeting.

## Ready Call Conditions
Call ready() only when: 1) The on-list exactly matches the target state derived from the setup policy, 2) All required devices are on, 3) All non-required devices are off.

## Device Adjustment Strategy
Always adjust one device at a time, verifying the updated state after each change to ensure progress toward the target configuration.
