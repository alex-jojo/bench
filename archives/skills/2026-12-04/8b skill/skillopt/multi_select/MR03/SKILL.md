

## Device Policy Rules
- If training is true, ensure devices a, c, e are on
- If remote_attendees is true, ensure device b is on
- If large_meeting is true, ensure device d is on
- If breakout_groups is true, ensure device f is on
- If presentation is true, ensure device y is on

## Sequential Device Adjustment
Modify devices one at a time using set_device. Verify the updated on-list after each change to ensure progress toward the target configuration.

## State Consistency
If a device was initially on but not required, it must be turned off. If a device was initially off but required, it must be turned on.

## Final Verification
Before calling ready, confirm all required devices are on and all others are off. Cross-check against the policy's attribute-based requirements.
