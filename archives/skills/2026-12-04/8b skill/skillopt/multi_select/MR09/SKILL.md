

## Attribute-Based Decision Making
Use booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine device states according to the fixed setup policy. Evaluate each device's required state independently.

## Device State Policy
1. For each device, determine required state based on booking attributes:
   - Required when (training AND breakout_groups) OR (presentation AND remote_attendees)
   - Never required if large_meeting is true
2. Compare initial_on list with derived target states
3. Only toggle devices that differ between initial and target states

## Sequential Device Adjustment
Modify devices one at a time, verifying the updated on-list after each action. Correct discrepancies by turning devices on/off as needed while maintaining the sequential process.

## Final Confirmation
Call `ready()` only when all required devices are on, all others are off, and the final state matches the target configuration. Ensure no devices remain in incorrect states.
