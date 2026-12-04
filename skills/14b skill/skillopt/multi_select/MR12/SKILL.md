

## Device State Evaluation Policy
For each device, determine its required state by evaluating up to two of the five booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) as per the venue's fixed setup policy. Use logical combinations of attributes to determine if a device should be on or off.

## Configuration Workflow
1. Analyze booking attributes to determine policy requirements
2. For each device in the catalog:
   a. Determine target state based on policy
   b. If current state differs, toggle the device
3. After all toggles, verify complete configuration matches policy requirements
4. Call ready() only when verification succeeds

## Execution Strategy
1. Analyze booking attributes to determine required devices
2. Adjust devices one at a time using set_device
3. Confirm each change by checking the updated on-list
4. Disable any devices not needed for the current configuration
5. Call ready() only when the final target state is achieved
- Make the minimal number of device changes necessary to achieve the target configuration

## Error Prevention
- Never assume initial state correctness; always align with target configuration
- Never make multiple changes without verifying the state
- Avoid leaving devices in intermediate states
- Use the reward feedback to confirm first-time state corrections
