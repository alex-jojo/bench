

## Policy Evaluation Framework
1. Analyze booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine device requirements
2. For each device, check if it's required based on up to two attributes using the fixed setup policy
3. If presentation=true → projector devices must be on
4. If remote_attendees=true → video conferencing equipment must be on
5. If training=true → additional lighting must be activated
6. If large_meeting=true → all audio devices must be configured
7. If breakout_groups=true → auxiliary power outlets must be enabled

## Device Configuration Process
For each device in the catalog:
1. Compare current state with policy-derived target state
2. If required and off → execute `set_device(device, true)`
3. If not required and on → execute `set_device(device, false)`
4. Only modify one device at a time and confirm with updated on-list

## Systematic Execution
- Create separate lists for devices to turn on and off based on policy evaluation
- Execute `set_device` actions sequentially: on-list first, then off-list
- Verify each change with the updated on-list before proceeding

## Final Verification Protocol
Before calling `ready()`:
1. Confirm all required devices are on
2. Confirm all non-required devices are off
3. Validate final on-list matches policy-derived target state
4. Only call `ready()` when room configuration is fully correct
