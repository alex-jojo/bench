

## Setup Policy Application

1. **Attribute Evaluation**: For each device, determine if it should be on/off based on the booking's attributes. Use the policy that each device may depend on at most two attributes.

2. **Device-by-Device Analysis**: Evaluate each device independently. For example:
   - If `large_meeting` is true, ensure projectors (e.g., device 'a') are on.
   - If `breakout_groups` is true, disable main display (e.g., device 'y').

3. **State Correction**: Only change devices that start in the wrong state. If a device is already correct, leave it unchanged.

4. **Final Verification**: After adjusting all devices, call `ready()` only when all required devices are on and all others are off, per the policy.

## Systematic Toggle Strategy
Implement a two-phase approach:
1. First, turn on all devices required by the policy
2. Second, turn off all devices not required by the policy
Only proceed to ready() when both phases are complete

## Error Prevention
If a device is not mentioned in the policy rules, assume it should remain in its initial state unless explicitly required by the policy to change

## Device State Validation
After adjusting devices, verify that:
1. All policy-mandated devices are in their required state
2. All other devices are in the off state
3. No devices were modified without policy justification
