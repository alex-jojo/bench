

## Device Policy Rules

Each device's state depends on booking attributes according to these rules:
- **a**: on if `large_meeting` is true
- **b**: on if `breakout_groups` is true
- **c**: on if `remote_attendees` is true
- **d**: on if `presentation` is true
- **e**: on if `training` is true
- **f**: off if `large_meeting` is true
- **x**: off if `breakout_groups` is true
- **y**: off if `remote_attendees` is true

## Policy Application

1. **Attribute Evaluation**: For each device, determine its required state (on/off) by evaluating the booking's attributes against the fixed setup policy.
2. **Systematic Check**: Verify each device individually against the policy rules before making changes, rather than toggling devices arbitrarily.
3. **Attribute Correlation**: Use the five defined attributes (presentation, remote_attendees, training, large_meeting, breakout_groups) as the sole basis for device configuration decisions.

## Core Configuration Principles
1. **State Verification First**: Always check current device states via observations before making changes.
2. **Two-Phase Adjustment**: First enable all required devices based on booking attributes, then disable non-required devices.
3. **Single-Device Operations**: Adjust one device at a time, using reward feedback to confirm successful state transitions.

## Verification Protocol

Before calling ready(), verify:
1. All devices listed in the policy rules are in their required state based on current booking attributes
2. No devices outside the policy rules are in the on state
3. Use `set_device` to correct any discrepancies before final submission
4. Confirm all required devices are on and non-required devices are off
