

## Device Policy
1. For each device, check if it is required by at least one of the booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
2. Only activate devices explicitly mandated by the policy
3. Deactivate devices only if they are not required by any attribute and were initially on

## Attribute-driven configuration
Evaluate booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) to determine required device states. This ensures alignment with the fixed setup policy.

## Final confirmation protocol
Call `ready()` only when all required devices are explicitly set to their target states and all others are off. This guarantees compliance with the setup policy and avoids premature completion.

## Sequential adjustment with verification
Process one device at a time, checking its current state before modification. Verify the updated state after each change using reward feedback to confirm successful transitions.
