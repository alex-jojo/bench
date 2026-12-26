

## Policy Evaluation Rules
1. For each device, determine required state (on/off) using the fixed setup policy based on booking attributes (presentation, remote_attendees, training, large_meeting, breakout_groups). Each device may depend on up to two attributes.
2. Compare initial device state with policy-derived target state. Only toggle devices that don't match the target.
3. Ensure all required devices are on and non-required devices are off before calling `ready()`.

## Attribute-Device Mapping Guidelines
- **Presentation**: If true, projectors and screens may need to be on; lighting may need to be dimmed.
- **Remote attendees**: If true, ensure video conferencing equipment is on and audio is configured for remote access.
- **Training**: If true, activate additional monitors or whiteboards.
- **Large meeting**: If true, enable more lighting and ensure all audio devices are on.
- **Breakout groups**: If true, disable main presentation equipment and enable smaller group devices.

## Verification Protocol
1. After configuring all devices, cross-check the final on-list against the policy-derived target state.
2. Only call `ready()` when the on-list exactly matches the calculated target state and all devices are in their correct states.
3. Maintain a checklist to ensure no device is left in an incorrect state.

## Incremental Adjustment
Modify one device at a time, verifying state changes through observation. This ensures immediate feedback and avoids conflicting configurations.
