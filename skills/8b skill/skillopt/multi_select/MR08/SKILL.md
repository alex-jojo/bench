

## Determine Target State
1. For each booking attribute (presentation, remote_attendees, training, large_meeting, breakout_groups):
2. Apply fixed policy rules to identify required devices (e.g., training=true → devices a,b,c must be on; presentation=true → projector (device x) must be on; remote_attendees=true → video conferencing devices must be on; large_meeting=true → additional lighting/AV equipment must be on; breakout_groups=true → extra monitors/splitter devices must be on)
3. Compare with initial_on list to identify devices needing toggling

## Validate Changes
1. Before setting any device, confirm its target state matches attribute-based policy
2. Only toggle devices that are in incorrect state according to the determined target

## Final State Verification
Before calling ready, cross-check the current on-list against the target state derived from booking attributes. Ensure all required devices are on and all others are off.

## State Correction
Always verify initial device states and turn off any device that was on but should be off according to the policy. When adjusting devices, modify one at a time and verify reward feedback before proceeding to the next device. Only call ready() after confirming all required devices are in their target state and all others are off.
