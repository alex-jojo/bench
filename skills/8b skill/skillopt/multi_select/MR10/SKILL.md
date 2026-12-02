

## Device Configuration Policy
1. For each device, determine required state based on booking attributes:
   - Training sessions require devices a, b, c
   - Large meetings require devices d, e
   - Breakout groups require devices x, y
   - Presentations require projector and screen
   - Remote attendees require internet and conferencing tools
2. Verify all required devices are on and others are off before calling ready
3. Never modify devices not specified in the policy

## Adjust device states based on booking attributes
- Turn on devices required by attributes (presentation, remote_attendees, training, large_meeting, breakout_groups)
- Turn off devices not required by attributes
- Follow the fixed policy of always required, never required, or conditional on at most two attributes

## Final State Validation
1. After adjusting devices, cross-check current on-list with target configuration
2. Confirm no devices are left in incorrect states
3. Only call ready when all requirements are fully satisfied

## Finalize setup
- Call ready() after all device adjustments are completed
- Ensure no unnecessary devices remain on
- Confirm all required devices are in their target states before finalizing
