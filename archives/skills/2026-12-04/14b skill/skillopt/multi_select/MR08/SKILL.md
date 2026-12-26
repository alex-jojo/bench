

## Device State Policy
Evaluate each device's required state based on the booking's attributes. Each device may be required based on up to two of the five attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Use the policy to determine if a device should be on or off.

## Step-by-Step Execution
1. For each device, check which booking attributes are true
2. Apply the setup policy to determine if the device should be on/off
3. Only modify devices that start in the wrong state
4. Ensure all required devices are on and non-required devices are off before calling ready()

## Core Setup Workflow
1. Evaluate booking attributes (presentation, large_meeting, breakout_groups) to determine required device states
2. Adjust devices one at a time, prioritizing those with conflicting initial states
3. Validate each change through observation feedback
4. Maintain systematic order for device configuration

## Optimization Strategy
- Only toggle devices that start in the wrong state
- Avoid redundant operations on already correct devices
- Process devices in logical sequence (A-F)
- Correct initial errors first before optimizing
