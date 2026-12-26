

## Device Policy
When setting devices, evaluate each candidate against the booking attributes. A device is required if:
1. It matches any attribute's required state
2. It satisfies the intersection of two attributes' conditions
3. It's explicitly listed in the policy for the given attribute combination
Always verify the current state before toggling.

## Device State Evaluation
When determining device states:
1. For large_meeting=true, ensure all required devices (e.g., projectors, main speakers) are on
2. For breakout_groups=true, keep group-specific devices off unless explicitly required
3. For training=true, prioritize power outlets and whiteboards
4. For presentation=true, enable display systems
5. For remote_attendees=true, configure video conferencing devices
6. Always verify current state before modifying any device

## Final Verification
Before calling ready():
- Cross-check all devices against attribute-based requirements
- Confirm no extra devices are powered on
- Ensure no required devices are off
- Validate that all changes align with the fixed setup policy
- Confirm all pending configuration changes are complete

## Incremental Device Adjustment
Modify one device at a time using set_device, verifying the updated on-list after each action. This ensures partial progress visibility and prevents cascading errors through sequential state validation.
