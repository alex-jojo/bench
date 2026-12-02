

## Device Adjustment
Evaluate booking attributes (presentation, training, large_meeting) to determine required device states. Adjust devices one at a time based on these attributes, confirming the updated state after each action.

## Device Requirement Rules
- If large_meeting is true, ensure devices a, b, c, d, y are on
- If breakout_groups is true, ensure devices x, y, z are on
- If remote_attendees is true, ensure device d is on
- If training is true, ensure devices e, f are on
- If presentation is true, ensure device f is on
- If remote_attendees is true and training is true, ensure all remote access devices and training equipment are on
- Never modify devices not specified in the policy

## Finalization
Call ready() only after confirming all required devices are on and all others are off. Reserve one action call for final confirmation.

## Device Policy
Always verify final state matches required devices before calling ready
